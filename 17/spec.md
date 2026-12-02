# Spec — The defective-by-default mandate for pre-provided OCR text layers (snea-lib surfaces)

## 1. Intent and Executive Summary

- **Problem Statement** — The shared family library serves the family's proofing/review machinery — "the machinery serves any derived text layer" (its `AGENTS.md` framing; the README's `snea_lib.proofing` section) — and its repository states no evidential assumption for pre-provided embedded text layers. The repo also carries rule-data citing a pre-provided-layer source directly: `src/snea_lib/derivation/rules/reversed_rules.yaml` registers `source: prince-speck-1904` in its `source_registry` (citing the research card as parent record) with no provenance disclosure — so both the future-facing and current-facing sides of the class are open in this repo.
- **Root Cause / Motivation** — The repo's conventions were authored before the class was named; the machinery's documentation characterizes accepted inputs ("any derived text layer") without evidential classification, and the rule-data's source registry carries source rows without disclosure discipline. It must be solved now because the family mandate (the developer's 2026-12-01 directive and the sibling specs) requires the assumption to stand in every repository of the family, and this repository is the machinery any family consumer mounts.
- **Approach Chosen** — The assumption clause enters `AGENTS.md` (a standing section matching the repo's existing enforced-section shape); the README's `snea_lib.proofing` section carries the machinery-facing statement (review records and proofing results produced over a pre-provided layer's text carry the unverified-provenance disclosure until the page-image verification receipt exists); the derivation rule-data's pre-provided-source registration rows gain the additive disclosure field (retro-scope: the `source_registry` P&S row); a standing enforcement check rides the repo's suite (its own command table).
- **Alternatives Considered & Why Discarded** — (a) Machinery API-level enforcement (behavior changes in `snea_lib.proofing`) — discarded: scope creep beyond the mandate; the API semantics are `snea-lib#4`'s machinery domain, and the mandated fix is the standing assumption. (b) README-only — discarded: the conventions must carry the standing clause for repo work; the README serves the machinery's consumers. (c) Skip the retro-scope here (treat the repo as preventive-only) — discarded: fact-decidable mismatch — the `source_registry` row registering `prince-speck-1904` is a live in-class surface (executed grep), so the disclosure duty applies.
- **Key Design Decisions** — (1) Conventions + documentation + a check; no library code behavior changes. (2) The clause mirrors the sibling specs' single class definition (one class statement family-wide; the boundary sentences identical). (3) The retro-scope is additive: the rule-data rows gain a disclosure field; no statement text is rewritten. (4) The check asserts clause presence and runs the synthetic fixture, riding `snea-lib/test/` under the repo's documented commands.
- **User Intent / Original Prompt** — "it is supposed to be an assumption that all OCR pre-provided in PDFs is defective. this needs to be mandated in the root repo. file a fix spec." (2026-12-01) — followed by — "and also add specs to add this to the other repos as well" (2026-12-01).

## 2. Not Included

- Machine-code behavior changes in the library's machinery — the assumption lands as conventions + documentation + a check; the machinery's API semantics remain the `snea-lib#4` machinery spec's domain.
- Born-digital text layers and the library's own pipeline output — out of class.
- The other repositories' surfaces — the two sibling specs' scope: `Brothertown-Language/snea-phonetics#249` (the root record/conventions surfaces) and `Brothertown-Language/algonquian-library#119` (the corpus MANIFEST and rule amendment).
- Statement rewrites in the rule-data files — the retro-scope is additive disclosure content only.

## 3. Requirements

- **R-1** — The repository's `AGENTS.md` SHALL state the assumption clause under a standing section header: text pre-provided inside a PDF as an embedded text layer — publisher/vendor/digitizing-service OCR and extraction derivatives (`pdftotext`-of-text-layer products; vendor-supplied djvu/.txt text) — is defective by default (character-level corruption is the expectation); it is never verified evidence without a page-image verification receipt. The clause SHALL state the class boundary (born-digital layers out of class; the library's own pipeline output governed by the pass-time conventions it serves) and the preventive+discovery-time duty (a surface discovered sourcing a pre-provided layer carries the disclosure).
- **R-2** — The repository's `README.md` SHALL carry a machinery-facing statement of the assumption in the `snea_lib.proofing` section: a review record or proofing result produced over a pre-provided layer's text carries the unverified-provenance disclosure until the page-image verification receipt exists.
- **R-3** — The derivation rule-data's pre-provided-source registration rows SHALL carry the additive provenance-disclosure field with verification state (retro-scope: the `reversed_rules.yaml` `source_registry` row registering `prince-speck-1904`).
- **R-4** — A standing enforcement check SHALL exist in this repo's suite: it asserts the AGENTS.md clause presence and fails on a synthetic undisclosed fixture representing a review record or registration row sourced from a pre-provided layer.

## 4. Success criteria

| ID | Criterion | Class | Instrument |
|----|-----------|-------|------------|
| SC-1 | AGENTS.md carries the assumption clause with the class definition, the never-verified-without-receipt rule, the class boundary, and the preventive/discovery-time duty | structural | grep the section header and each clause component's presence |
| SC-2 | README.md's `snea_lib.proofing` section carries the machinery-facing assumption statement | structural | grep the README section for the statement |
| SC-3 | The rule-data's pre-provided-source registration rows carry the additive disclosure field (retro-scope: the source_registry P&S row) | structural | executed sweep over the rule-data yaml rows' source entries |
| SC-4 | The standing check fails on the synthetic undisclosed fixture, passes the disclosed form, and asserts the AGENTS.md clause presence; it runs in this repo's suite | behavioral | executed pytest output |

## 5. Dependencies

| Reference | Relationship | Status |
|-----------|--------------|--------|
| `snea-lib#4` | The machinery spec owns the API semantics; this spec's mandate stays outside its code surface | satisfied |
| `Brothertown-Language/snea-phonetics#249` | The sibling spec owning the root's surfaces (the mandate's root-repo home) | filed |
| `Brothertown-Language/algonquian-library#119` | The sibling spec owning the corpus's surfaces | filed |
| The repo's command table (`AGENTS.md` Commands section) | The check rides the documented suite commands | satisfied |

## 6. Traceability

| Requirement | Verified by |
|-------------|-------------|
| R-1 | SC-1 |
| R-2 | SC-2 |
| R-3 | SC-3 |
| R-4 | SC-4 |

Every SC traces to exactly one requirement and every requirement to at least one SC; no orphan rows.

## 7. Documentation Sources

| Source | Type | Location | Verification |
|--------|------|----------|--------------|
| The library's conventions framing ("the machinery serves any derived text layer") | conventions | `AGENTS.md` (full read) | read 2026-12-01 |
| The proofing machinery's README section | documentation | `README.md` ll.3–12 | read 2026-12-01 |
| The `source_registry` P&S row (`source: prince-speck-1904`, parent-record card_ref) | rule data | `src/snea_lib/derivation/rules/reversed_rules.yaml` l.63–65 | read 2026-12-01 |
| The P&S literature observation in the forward laws | rule data | `src/snea_lib/derivation/rules/forward_laws.yaml` l.151 | read 2026-12-01 (class note: literature-level observation, not a layer-derived value) |
| #4 — the OCR-sourcing proofing machinery spec | sibling spec | `.issues/4/spec.md` ll.10–52 | grep-read 2026-12-01 |
| The family mandate's sibling specs | specs | `Brothertown-Language/snea-phonetics#249`, `Brothertown-Language/algonquian-library#119` | filed 2026-12-01 |

## 8. Cost Frame

- **SC-1 / SC-2** — Acting: one AGENTS.md section and one README statement; verifying: two greps. Skipping: the family's machinery repository states no evidential expectation, and every consumer mounts it without the assumption.
- **SC-3** — Acting: one additive disclosure field on a registration row; skipping: the rule-data's provenance registry stays silent on the class.
- **SC-4** — Acting: one standing test; skipping: no detector in the shared machinery's home repo.

## 9. Edge Cases

| Condition | Expected behavior | Resolution |
|-----------|-------------------|------------|
| A machinery review record produced over a pre-provided layer's text | The record carries the unverified-provenance disclosure until the page-image verification receipt exists | the receipt replaces the disclosure at the same field (R-2's statement) |
| A born-digital layer consumed by the machinery | Out of class — no disclosure; the class facts come from the consuming repo's provenance surfaces | fact-decidable skip |
| A future dataset/registration surface adopting a pre-provided-layer source | The clause's discovery-time duty applies at adoption | the disclosure field lands with the adoption |
| A rule-data row whose source citation is a literature-level observation (not layer-derived text) | Out of the disclosure class — the checker's skip carries the row-class fact | fact-decidable skip (the forward_laws class) |

## 10. Completion gate

Every success criterion passes before the deliverable is complete; partial implementation is not permitted.

---

Co-authored with AI: OpenCode (huggingface/zai-org/GLM-5.3-Flash)
