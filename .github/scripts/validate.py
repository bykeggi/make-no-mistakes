"""Validate the public MNM package structure from any working directory."""

import json
import re
import sys
from pathlib import Path, PureWindowsPath
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

try:
    import yaml
    from markdown_it import MarkdownIt
except ImportError as exc:
    sys.exit(f".github/scripts/requirements.txt: missing validator dependency ({exc})")

ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / "skills"
EXPECTED_SKILLS = frozenset({
    "mnm-break-me-not", "mnm-crystal-clear", "mnm-development-execution-enforcement",
    "mnm-development-worktree-discipline", "mnm-execution-compliance-evaluation",
    "mnm-explicit-request-enforcement", "mnm-lean-execution", "mnm-lookateme",
    "mnm-millisecond-performance-engineering", "mnm-plan-continuity-enforcement",
    "mnm-positive-framing", "mnm-proof-of-build", "mnm-qa-compass",
    "mnm-required-skills-preflight", "mnm-slop-not",
})
PLUGIN = "make-no-mistakes"
SKILL_ID = r"mnm-[a-z0-9]+(?:-[a-z0-9]+)*"
MARKDOWN = MarkdownIt("commonmark").enable("table")
# Inspect destinations even when the renderer would reject them. We never render links.
MARKDOWN.validateLink = lambda destination: True
ERRORS = set()


def error(path, message):
    ERRORS.add(f"{path.relative_to(ROOT).as_posix()}: {message}")


def read(path):
    if not path.resolve().is_relative_to(ROOT):
        raise ValueError("file resolves outside the repository")
    return path.read_text(encoding="utf-8")


def unique_mapping(pairs):
    data = {}
    for key, value in pairs:
        if not isinstance(key, str) or key in data:
            raise ValueError(f"non-string or duplicate mapping key {key!r}")
        data[key] = value
    return data


class MetadataLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        self.flatten_mapping(node)
        return unique_mapping(self.construct_pairs(node, deep=deep))


def mapping(value):
    if not isinstance(value, dict):
        raise ValueError("expected a mapping")
    return value


def string_fields(data, *fields):
    for field in fields:
        if not isinstance(data.get(field), str) or not data[field].strip():
            raise ValueError(f"{field} must be a nonempty string")


def string_list(data, field):
    values = data.get(field)
    if not isinstance(values, list) or any(not isinstance(v, str) or not v.strip() for v in values):
        raise ValueError(f"{field} must be an array of nonempty strings")


def frontmatter(path):
    opening, _, remainder = read(path).partition("\n")
    header = re.split(r"^---[ \t]*$", remainder, maxsplit=1, flags=re.MULTILINE)
    if opening != "---" or len(header) != 2:
        raise ValueError("expected a YAML mapping between opening and closing --- lines")
    # Preserve the source line numbers while removing YAML from the Markdown input.
    body = "\n" * (header[0].count("\n") + 1) + header[1]
    return mapping(yaml.load(header[0], Loader=MetadataLoader)), body


def local_path(base, value):
    if "\\" in value or PureWindowsPath(value).drive or value.startswith("/"):
        raise ValueError(f"expected a relative path, got {value!r}")
    target = (base / value).resolve()
    if not target.is_relative_to(ROOT):
        raise ValueError(f"path escapes the repository: {value!r}")
    return target


def svg(path):
    body = read(path)
    if re.search(r"<!\s*(?:DOCTYPE|ENTITY)\b", body, re.IGNORECASE):
        raise ValueError("SVG document types and entities are unsupported")
    if ElementTree.fromstring(body).tag != "{http://www.w3.org/2000/svg}svg":
        raise ValueError("expected an SVG root element in the SVG namespace")


def skill_refs(path, content, pattern):
    for name in re.findall(pattern, content):
        if name not in EXPECTED_SKILLS:
            error(path, f"unknown shipped skill reference {name!r}")


def check_metadata(path, directory_name):
    data = mapping(yaml.load(read(path), Loader=MetadataLoader))
    interface = mapping(data.get("interface"))
    string_fields(interface, "display_name", "short_description", "icon_small", "icon_large")
    if not interface["display_name"].startswith("MNM "):
        raise ValueError("interface.display_name must start with 'MNM '")
    for field in ("icon_small", "icon_large"):
        icon = local_path(SKILLS / directory_name, interface[field])
        if not icon.is_relative_to(SKILLS / directory_name) or icon.suffix.lower() != ".svg":
            raise ValueError(f"interface.{field} must reference an SVG within the skill package")
        try:
            svg(icon)
        except (OSError, ValueError, ElementTree.ParseError) as exc:
            error(icon, f"referenced by {path.relative_to(ROOT).as_posix()} ({field}): {exc}")
    if "default_prompt" in interface:
        string_fields(interface, "default_prompt")
        skill_refs(path, interface["default_prompt"], rf"\$({SKILL_ID})\b")
    if "policy" in data:
        policy = mapping(data["policy"])
        if "products" in policy:
            string_list(policy, "products")
        if "allow_implicit_invocation" in policy and not isinstance(policy["allow_implicit_invocation"], bool):
            raise ValueError("policy.allow_implicit_invocation must be a boolean")


def anchors(body):
    used = set()
    tokens = MARKDOWN.parse(body)
    for index, token in enumerate(tokens):
        if token.type != "heading_open":
            continue
        label = "".join(t.content for t in tokens[index + 1].children if t.type in {"text", "code_inline"})
        slug = re.sub(r"[^\w -]", "", label.lower()).replace(" ", "-")
        anchor, suffix = slug, 1
        while anchor in used:
            anchor = f"{slug}-{suffix}"
            suffix += 1
        used.add(anchor)
    return used


def check_destination(path, destination):
    url = urlsplit(destination)
    windows_drive = len(url.scheme) == 1 and PureWindowsPath(unquote(destination)).drive
    if url.scheme == "file" or windows_drive:
        raise ValueError(f"absolute file destination {destination!r}")
    if url.scheme or url.netloc:
        return
    target = local_path(path.parent, unquote(url.path)) if url.path else path
    if not target.exists():
        raise ValueError(f"missing local destination {destination!r}")
    if url.fragment and target.suffix.lower() == ".md":
        body = frontmatter(target)[1] if target.name == "SKILL.md" else read(target)
        if unquote(url.fragment) not in anchors(body):
            raise ValueError(f"unknown Markdown heading in {destination!r}")


def check_markdown(path, body):
    routing = path == SKILLS / "mnm-required-skills-preflight/references/routing-map.md"
    in_table = False
    for token in MARKDOWN.parse(body):
        if token.type in {"table_open", "table_close"}:
            in_table = token.type == "table_open"
        for child in token.children or []:
            if child.type == "link_open":
                destination = child.attrGet("href")
            elif child.type == "image":
                destination = child.attrGet("src")
            else:
                destination = None
            if destination is not None:
                try:
                    check_destination(path, destination)
                except (OSError, ValueError, yaml.YAMLError) as exc:
                    location = f"line {token.map[0] + 1}: " if token.map else ""
                    error(path, f"{location}{exc}")
            if child.type == "text":
                skill_refs(path, child.content, rf"\$({SKILL_ID})\b")
            if routing and in_table and child.type in {"text", "code_inline"}:
                skill_refs(path, child.content, rf"\b({SKILL_ID})\b")


def validate_skills():
    if not SKILLS.is_dir() or SKILLS.resolve() != SKILLS:
        error(SKILLS, "expected an in-repository skills directory")
        return
    present = {path.name for path in SKILLS.iterdir() if path.is_dir() or path.is_symlink()}
    for name in sorted(EXPECTED_SKILLS - present):
        error(SKILLS / name, "expected skill package is missing")
    for name in sorted(present - EXPECTED_SKILLS):
        error(SKILLS / name, "unexpected or incorrectly named skill package")
    declared = {}
    for name in sorted(present & EXPECTED_SKILLS):
        directory = SKILLS / name
        if directory.resolve() != directory or not directory.is_dir():
            error(directory, "expected a real skill directory")
            continue
        entrypoint = directory / "SKILL.md"
        try:
            data, body = frontmatter(entrypoint)
            string_fields(data, "name", "description")
            identity = data["name"]
            if identity != name or not re.fullmatch(SKILL_ID, identity) or len(identity) > 64:
                error(entrypoint, f"name must match the expected package name {name!r}, found {identity!r}")
            if identity in declared:
                error(entrypoint, f"duplicate declared name {identity!r} (also in {declared[identity]})")
            declared[identity] = entrypoint.relative_to(ROOT).as_posix()
            if len(data["description"]) > 1024:
                error(entrypoint, "description exceeds 1024 characters")
            check_markdown(entrypoint, body)
        except (OSError, ValueError, yaml.YAMLError) as exc:
            error(entrypoint, str(exc))
        for path, check in (
            (directory / "assets/icon.svg", svg),
            (directory / "agents/openai.yaml", lambda path: check_metadata(path, name)),
        ):
            try:
                check(path)
            except (OSError, ValueError, yaml.YAMLError, ElementTree.ParseError) as exc:
                error(path, str(exc))
        for path in sorted(directory.rglob("*.md")):
            if path != entrypoint:
                try:
                    check_markdown(path, read(path))
                except (OSError, ValueError) as exc:
                    error(path, str(exc))


def validate_context_routing():
    registry = ROOT / "core/skill-aliases.json"
    try:
        aliases = mapping(json.loads(read(registry), object_pairs_hook=unique_mapping))
        if any(not isinstance(skill, str) for skill in aliases.values()):
            raise ValueError("each skill abbreviation must map to a string identifier")
        if len(aliases) != len(EXPECTED_SKILLS) or set(aliases.values()) != EXPECTED_SKILLS:
            raise ValueError("abbreviations must map one-to-one to the shipped skills")
        exceptions = {"mnm-required-skills-preflight": "RSF", "mnm-lookateme": "LAM", "mnm-qa-compass": "QAC"}
        for alias, skill in sorted(aliases.items()):
            initials = "".join(word[0].upper() for word in skill.split("-")[1:])
            expected_alias = exceptions.get(skill, initials)
            if alias != expected_alias:
                error(registry, f"{skill} must use abbreviation {expected_alias}, found {alias!r}")
    except (OSError, ValueError) as exc:
        error(registry, str(exc))

    contract = ROOT / "core/CONTEXT-ROUTING.md"
    try:
        check_markdown(contract, read(contract))
    except (OSError, ValueError) as exc:
        error(contract, str(exc))


def validate_manifests():
    versions = {}
    for platform, plugin_path, market_path in (
        ("Codex", ".codex-plugin/plugin.json", ".agents/plugins/marketplace.json"),
        ("Claude", ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"),
    ):
        path = ROOT / plugin_path
        try:
            data = mapping(json.loads(read(path), object_pairs_hook=unique_mapping))
            string_fields(data, "name", "version", "description", "homepage", "repository", "license")
            string_fields(mapping(data.get("author")), "name", "url")
            string_list(data, "keywords")
            if data["name"] != PLUGIN or not re.fullmatch(r"\d+\.\d+\.\d+(?:[-+][\w.+-]+)?", data["version"]):
                raise ValueError(f"expected plugin {PLUGIN!r} with a version such as 0.1.0")
            versions[path] = data["version"]
            if platform == "Codex":
                string_fields(data, "skills")
                if local_path(ROOT, data["skills"]) != SKILLS or not SKILLS.is_dir():
                    raise ValueError("skills must resolve to the repository's skills directory")
                interface = mapping(data.get("interface"))
                string_fields(interface, "displayName", "shortDescription", "longDescription",
                              "developerName", "category", "websiteURL")
                for field in ("capabilities", "defaultPrompt"):
                    string_list(interface, field)
        except (OSError, ValueError) as exc:
            error(path, str(exc))

        path = ROOT / market_path
        try:
            data = mapping(json.loads(read(path), object_pairs_hook=unique_mapping))
            if data.get("name") != PLUGIN or not isinstance(data.get("plugins"), list) or len(data["plugins"]) != 1:
                raise ValueError(f"expected marketplace {PLUGIN!r} with one plugin entry")
            entry = mapping(data["plugins"][0])
            if entry.get("name") != PLUGIN:
                raise ValueError(f"plugins[0].name must be {PLUGIN!r}")
            if platform == "Codex":
                string_fields(mapping(data.get("interface")), "displayName")
                string_fields(entry, "category")
                string_fields(mapping(entry.get("policy")), "installation", "authentication")
                source = mapping(entry.get("source"))
                string_fields(source, "path")
                if source.get("source") != "local" or local_path(ROOT, source["path"]) != ROOT:
                    raise ValueError("plugins[0].source must point to the local repository root")
            else:
                string_fields(data, "description")
                string_fields(mapping(data.get("owner")), "name", "url")
                string_fields(entry, "source", "description")
                if local_path(ROOT, entry["source"]) != ROOT:
                    raise ValueError("plugins[0].source must point to the local repository root")
        except (OSError, ValueError) as exc:
            error(path, str(exc))

    if len(set(versions.values())) > 1:
        for path, version in versions.items():
            error(path, f"version {version!r} disagrees with the other plugin manifest")


if __name__ == "__main__":
    validate_skills()
    validate_manifests()
    validate_context_routing()
    if ERRORS:
        for message in sorted(ERRORS):
            print(message, file=sys.stderr)
        sys.exit(1)
    print(f"Structure valid for {len(EXPECTED_SKILLS)} skills, context routing, aliases and manifests.")
