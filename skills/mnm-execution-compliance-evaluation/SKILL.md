---
name: mnm-execution-compliance-evaluation
description: Evaluate substantive outputs, plans, prompts, artifacts and execution reports against their applicable skills, user requirements and acceptance criteria. Apply before delivery and when asked to review or re-evaluate work. Correct preventable deficiencies before release, preserve authorization boundaries, distinguish compliance from verified execution, and avoid redundant evaluation cycles. Integrate with MNM and domain-specific skills without replacing them.
---
# MNM Execution Compliance Evaluation

Original Make No Mistakes (MNM) skill. Legacy identifier: `execution-compliance-evaluation`.

Provenance: folded from the Development-QA delta; package parity and runtime validation pending. Ownership versus the installed skill catalog pending confirmation.

## Purpose
Make evaluation an actual pre-delivery decision gate, not an acknowledgment that skills were loaded. Apply across development, marketing, design, research, documentation, security and other substantive work. No connector is required; use authorized evidence sources when necessary.

## Evaluate the actual deliverable
1. Identify the requested outcome, current stage, explicit constraints, approved decisions and applicable execution skills. Load required instructions according to their own freshness rules. Do not load unrelated skills or substitute summaries for mandatory reads.
2. Derive concrete checks from those instructions and the user's requirements. Check the actual proposed output, not the intended approach. Include completeness, factual support, scope, safety, quality, feasibility and economy where relevant. Preserve domain-specific acceptance criteria.
3. For development, enforce Simplest, Safest, Fastest in that order, with safety a hard constraint. Check necessity, evidence reuse, exact authorization, worktree boundaries, minimum reads, consolidated execution, credit efficiency, verification scope and observable finish line. Remove unnecessary work rather than adding ceremonies.
4. Check prerequisites and dependencies together. Distinguish confirmed availability from assumptions. Prefer existing evidence and mechanisms; do not send an agent to rediscover a known blocker. Where execution is conditional, specify the exact condition, safe action and stopping point.
5. Correct all preventable deficiencies internally before delivering a requested ready-to-use output. Recheck affected criteria and interactions. Do not require the user to request repeated evaluations to obtain compliance. Do not silently change approved requirements, broaden scope or execute an action to make a check pass.

## Evidence and verdicts
Use PASS only when the actual output or observed evidence supports the criterion. Use PARTIAL for incomplete compliance, FAIL for a violated requirement, NR for unperformed verification, BLOCKED for a demonstrated prerequisite or authorization barrier, and N/A for genuinely inapplicable criteria. Explain material exceptions. Never upgrade a result merely because instructions were rewritten or a user expects a pass.

Separate three questions: (1) Does the deliverable comply with its instructions? (2) Are prerequisites established for execution? (3) Has execution or acceptance actually been verified? A compliant conditional prompt can still face an unresolved environment dependency. Never label execution ready or successful solely because the prompt is compliant.

Evaluate scope compliance, technical restriction, evidence provenance and human acceptance separately. Attribute reported execution to its source. Reserve independent verification for separately inspected evidence. An implementation, structural check or successful retry cannot establish untested behavior or erase an original failure. Local acceptance supplies no release authority. Preserve required independent QA and final human acceptance.

Evidence for runtime enforcement must identify the effective control, acting runtime and affected operation. A skill declaration, instruction or self-report is insufficient.

## Delivery and scope
- For creation or revision, evaluate privately and fix preventable defects before delivery. If a material deficiency cannot be corrected within authority, disclose it and withhold any unsupported readiness claim.
- For evaluation-only requests, provide a concise verdict, criterion/result/evidence table when useful, material findings and minimum corrections. Do not rewrite or execute unless requested.
- For execution reports, preserve accepted results, evaluate only new evidence and affected criteria, and identify the next authorized action. Do not rerun accepted checks without a concrete reason.
- For explicit re-evaluation, inspect the actual revised output against the same applicable criteria; do not automatically inherit previous verdicts.

Keep the evaluation proportionate. Do not introduce arbitrary scores, universal checklists, repeated self-review loops or extra agent tasks. Stop when the requested deliverable meets applicable requirements or a genuine blocker requires a user decision. Disclose remaining uncertainties and consequential assumptions. Never claim a skill guarantees compliance.

## MNM integration
Act as a cross-functional evaluation layer over existing policies. mnm-required-skills-preflight governs discovery; mnm-explicit-request-enforcement governs scope; mnm-plan-continuity-enforcement preserves decisions; domain skills govern execution. mnm-lean-execution and mnm-development-execution-enforcement remain authoritative for development. Do not replace, weaken or duplicate their substantive rules. Evaluation does not grant authorization, modify canonical policies, or replace human acceptance.

## Example
A profiling prompt prohibits rebuilding but depends on an unverified cross-platform artifact and unavailable read-only access. Do not mark executable readiness PASS. Prefer existing telemetry, require compatible runtime and enforceable access only if profiling remains necessary, and stop at a specific missing prerequisite. Preserve the request cap, security boundaries and prior accepted evidence. Distinguish corrected prompt compliance from unverified environment readiness.
