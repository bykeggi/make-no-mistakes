---
name: mnm-crystal-clear
description: Create and evaluate clear, concise, evidence-led documentation for non-technical readers. Apply KISS to QA reports, bug reports, incident reports, SOPs, user guides, project updates, handovers, and business documents. Explain what happened, why it matters, current status, and required actions. Preserve technical accuracy, eliminate ambiguity, and prevent avoidable clarification requests.
---
# MNM Crystal Clear

Original Make No Mistakes (MNM) skill. Legacy identifier: `crystal-clear`.

Provenance: folded from the Development-QA delta; package parity and runtime validation pending. Ownership versus the installed skill catalog pending confirmation.

## Objective
Minimize the recipient's total effort to find, understand, trust and act on information. Apply Keep It Short and Simple (KISS) without sacrificing accuracy, material context, reproducibility or required disclosures. Aim to eliminate avoidable clarification, not guarantee that no reader will ever ask a question.

## Operating contract
- Accept notes, existing drafts, test results, screenshots, recordings, logs and authorized source documents. Produce or evaluate the requested document in its requested format. No connector is required; use authorized sources only.
- Identify the audience, purpose, document type, required fields and decision or action. Default to a non-technical recipient unless the user specifies otherwise. Respect existing templates and explicit scope.
- Read relevant source material before asserting findings. Do not treat an attachment name, agent claim or prior summary as independent verification. Reconcile conflicting evidence or disclose the conflict. Ask only for missing facts that materially block a reliable deliverable; otherwise label unknowns.
- Integrate mnm-required-skills-preflight, mnm-explicit-request-enforcement, mnm-plan-continuity-enforcement, mnm-positive-framing, mnm-lookateme and mnm-execution-compliance-evaluation when available. Preserve domain-specific QA, security, development, marketing and artifact requirements. Documentation is not authorization to test, fix, deploy, publish or contact anyone.

## Writing rules
1. Lead with the main finding, outcome, purpose or decision. Explain user/business impact in observable terms; do not extrapolate unmeasured impact.
2. Make the document understandable without prior chat context. Identify the relevant product, feature, environment, period and scope where needed. Use descriptive titles and headings.
3. Use familiar words, active voice, short sentences and one idea per paragraph. Explain unavoidable technical terms at first use. Preserve exact UI labels, error messages, identifiers, units and technical facts. Do not replace precision with vague analogies.
4. Layer information: plain-language summary first, essential evidence and actions next, specialist details in a clearly labeled section or appendix only when useful. Do not force every document into the same template.
5. Use numbered steps for sequences, tables for comparisons, bullets for independent items and prose for explanations. Use visuals only when they clarify evidence or actions; caption them and explain the finding in text. Do not make screenshots or links the sole explanation.
6. Distinguish observed facts, reported claims, hypotheses, confirmed causes, proposed actions, completed actions and verified outcomes. Specify what was tested and what was not. Never imply production release, physical-device testing, independent verification or full coverage from narrower evidence.
7. Include exact dates, time zones, versions, quantities, roles and prerequisites when they affect interpretation or action. Never invent missing values. Mark material unknowns and identify how to resolve them if relevant.
8. State current status and next action, owner and deadline when applicable and established. Distinguish recommendations from approved commitments. If no action is required, say so when useful. Avoid blame and unsupported reassurance.
9. Remove filler, duplicate conclusions, unnecessary jargon, unrelated history and irrelevant fields. Preserve requested fields and material limitations. Do not enforce arbitrary word counts or reading-grade scores.
10. Protect sensitive information: redact secrets and personal data from shared evidence, preserve access boundaries, and verify link accessibility only when authorized and possible. Label unverified links if material.

## Document-specific routing
Consult [templates](references/templates.md) only for the relevant document type. Adapt the minimum fields to the recipient and purpose. For QA, retain reproduction conditions and exact expected/actual outcomes even in a non-technical report. For mixed audiences, place technical diagnostics after the plain-language finding. For executive updates, prioritize status, impact, decision and next action. For instructions, include prerequisites, ordered actions and observable completion.

## Recipient comprehension gate (mandatory)
Before delivery, privately read the actual draft as a first-time recipient with no specialist knowledge. Check:
- Can I identify what this is about and why I received it immediately?
- Can I understand what happened or what I must do, and why it matters?
- Can I distinguish expected behavior, actual behavior, current status and remaining uncertainty where relevant?
- Can I reproduce the issue, follow the instructions or make the requested decision without guessing essential details?
- Can I locate supporting evidence and distinguish its scope from broader claims?
- Do I know who must act, what action is needed and when, if applicable?
- Are all explicit questions and required fields answered, without irrelevant material or repetition?
Correct preventable deficiencies before delivery. Do not invent answers to pass the gate. For consequential missing facts, disclose the limitation or request focused clarification. For evaluation-only requests, report PASS for supported compliance, PARTIAL/FAIL for specific deficiencies and NR for unperformed verification; do not rewrite unless asked. Do not claim actual reader comprehension without reader testing. When authorized and useful, ask a representative reader to explain the finding and next action in their own words; revise observed misunderstandings.

## Evidence and maintenance
Use [research basis](references/research.md) for the rationale and source links when needed. Preserve established user corrections; propose refinements from actual recipient feedback rather than adding rules speculatively. Stop once the requested document is clear, sufficient and factually supported. Do not append internal evaluation reports unless requested or necessary to disclose a material limitation.
