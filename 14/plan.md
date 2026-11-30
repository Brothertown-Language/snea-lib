# Plan — snea-lib#14, Rule-generative derivation (the laws produce the daughter reflexes)

## 1. Goal

Implements snea-lib#14's spec: the sound-change laws of record
(`forward_laws.yaml`) gain the daughter-leg law records whose application
produces the corrected determinations (rows 22/23 Mp `hc`/`hs`; the š-side hC
rows → Mp `hsh`), the engine derives daughter reflexes by law application, the
inverse chain inverts the laws for its candidate sets, and the correspondence
tables (`forward_tables.yaml`, `reversed_rules.yaml`) retire from the
production path to evidence-of-record/oracle. Artifact surfaces:
`src/snea_lib/derivation/rules/forward_laws.yaml`, `engine.py`, `inverse.py`
(plus their module docstrings), the derivation tests, and the landing's
structural checks.

## 2. Execution surface

Repository: the `snea-lib` submodule (work lands there; its parent's recorded
pin stays as-is — the parent-side pin bump and the parent's cognate-join
consumption are the parent-side follow-up keyed to #14, out of scope).
Branch `14-rule-generative-derivation`, based on the verified trunk tip
`480b585` (verified live this session: remote tip and checkout agree). The
parent repo trunk is at its verified tip `b08aabfe`.

Tests run through the parent repository's documented toolchain — `uv run
pytest snea-lib/test/<file>.py -q` from the parent root, where the parent's
`pyproject.toml` pythonpath resolves `snea_lib` (per the parent's build/test
framework; no submodule-local toolchain). The default suite is the smoke+regression
gate (seconds-to-low-minutes).

Design rule binding every implementation item: the daughter-leg mechanism is
data-driven from the law records in `forward_laws.yaml` — engine code carries
NO new mapping keyed by row ids, chart cells, or individual forms for these
determinations (the spec's R-2 no-special-case clause; the pre-existing
`_CLUSTER_CELLS_PEA`/row-carry constants in `engine.py` are outside this
spec's scope and are not extended).

## 3. Items

**Item 1 — Daughter-leg laws of record + engine derivation (SC-1)**

- **Deliverable:** `forward_laws.yaml` carries daughter-leg law records for
  the corrected determinations — law-22 and law-23 reformulated to state the
  full chain (PA *hč/*ʔč → PEA *hč → the Mohegan-Pequot (Mp) reflex `hc`;
  PA *hs/*ʔs → PEA *hs → Mp `hs`), plus the š-side hC cluster rows' daughter
  legs → Mp `hsh` — each carrying its process, environment, ordering, and
  authority+date anchor (Goddard 1981 §§22/23 per the chart of record;
  the 2026-11-13 Cunningham correction). `engine.py` gains the daughter-leg
  derivation surface: laws whose `stage` names a daughter leg are dispatched
  from the loaded law data and applied after the chain legs, producing the
  daughter reflex in the result's stage forms + trace (conservative fallback
  unchanged where no law is stated and no attestation exists).
- **RED:** a default-suite test constructs the engine's rules with the
  correspondence-table entries (`forward_tables`, `reversed_rules`) replaced
  by a blocked mapping that raises on any read, then derives the rows-22/23
  chain exemplars (PA forms with the *hč/*ʔč and *hs/*ʔs clusters from the
  chart of record) and asserts the daughter reflexes equal
  the corrections-of-record (`hc`, `hs`). This fails now: no daughter-leg
  law exists, and no engine surface produces a daughter reflex.
- **GREEN:** the law records and the data-driven daughter-leg dispatch above;
  the RED test turns green over the blocked-loader configuration (table
  access never touched).
- **Tier marks:** authored test = `regression` tier (default gate; runs in
  every default suite).
- **Instrument:** `uv run pytest snea-lib/test/test_rule_generative.py -q`
  from the parent root, plus `uv run pytest snea-lib/test/test_forward_chain.py
  snea-lib/test/test_lawless_carry.py -q` (no regression).

**Item 2 — Law inversion for the inverse chain (SC-2)**

- **Deliverable:** `inverse.py` derives its candidate sets by inverting the
  laws of record (the forward chain + the new daughter-leg records): a
  daughter reflex is inverted over the law records to its PA-leg candidate
  set (`hc`/`hs` → the *hč/*ʔč- and *hs/*ʔs-cluster rows respectively; `hsh`
  → the š-side hC rows only), with genuine homophony kept as a multi-member
  flagged set. `reversed_rules.yaml` is no longer consulted on the inversion
  path (its role retires to evidence-of-record); the module docstring states
  the mechanism change and `reversed_rules.yaml`'s evidence-class disposition.
- **RED:** a default-suite test runs `InversionEngine` under the
  blocked-mapping configuration (`reversed_rules` access raises) and asserts
  the corrected reflexes' rule-derived candidate sets; fails now — the engine
  reads `reversed_rules` and no law inversion exists.
- **GREEN:** the law-inversion candidate mechanism over the law records; the
  RED test green under the blocked mapping.
- **Tier marks:** authored test = `regression` tier (default gate).
- **Instrument:** `uv run pytest snea-lib/test/test_rule_generative.py -q`;
  change area regression: `uv run pytest snea-lib/test/test_inverse.py
  snea-lib/test/test_cross_verify.py -q`.

**Item 3 — Confined fallback + homophony flag contract (SC-6)**

- **Deliverable:** the standing tests `test_lawless_carry.py` and
  `test_conservative_discipline.py` revised to the confined contract: the
  no-law/no-attestation inputs (with the correction-set determinations
  excluded) gap-mark/flag (never invent) over the rule-derived runs, and
  homophony inputs keep multi-member flagged candidate sets over the Item-2
  inversion. `test_rule_generative.py` carries the homophony fixture
  assertions where the existing fixtures don't already cover them.
- **RED:** after Items 1–2, the standing tests in `test_lawless_carry.py`
  that expect the carry path (or lookups the correction-set rows could have
  ridden) fail against current behavior or leave the confined domain
  unguarded — run first and observe the failing/unguarded state; the
  assertion "the fallback and flag survive confined" demonstrably fails
  against the suite as it stands.
- **GREEN:** the revisals above keep those tests green against the confined
  contract.
- **Tier marks:** revised/added tests = `regression` tier (default gate).
- **Instrument:** `uv run pytest snea-lib/test/test_lawless_carry.py
  snea-lib/test/test_conservative_discipline.py -q`.

**Item 4 — Corrections-of-record oracle assertions (SC-4)**

- **Deliverable:** the oracle test rows inside `test_rule_generative.py`
  (or a sibling oracle test file): each 2026-11-13 corrections-of-record
  fixture (rows 22/23 `hc`/`hs` and the affected reversed determinations)
  carries its chart-of-record authority and edition anchor
  (`docs/research/pa-pea-psnea-sound-continuum.md`, Goddard 1981 §§22/23;
  Cunningham correction dated 2026-11-13) and asserts against engine-derived
  outputs in the default suite.
- **RED:** the suite holds no anchored oracle fixture — running the oracle
  rows as written fails (no such rows exist in the suite; the run raises before
  any comparison), demonstrating the linguist's expected results hold nothing
  standing today.
- **GREEN:** the anchored fixtures green (authored against the engine outputs
  Items 1–2 derive; the RED's absence state is replaced by standing
  comparisons against real engine output).
- **Tier marks:** authored test = `smoke` tier (default always-run; the
  cheapest standing oracle).
- **Instrument:** `uv run pytest snea-lib/test/test_rule_generative.py -q`
  (full default gate: `uv run pytest snea-lib/test -q`).

**Item 5 — Structural landing checks (SC-3, SC-5)**

- **Deliverable:** the landing's structural verification — the landing diff
  shows the corrections of record as law-of-record state (reformulated
  daughter-leg laws with authority+date anchors; no correspondence-table
  cell edited for these determinations), no row-id/cell/form-keyed special-
  case branching for them in engine or rule code (grep), and the production
  modules' determination paths carry no `forward_tables`/`reversed_rules`
  consumption (grep + the blocked-loader runs of items 1–2 as runtime
  proof); each remaining in-repository consumer's disposition recorded
  (the rules package keeps exporting the tables as package data —
  evidence-of-record — stated in `rules/__init__.py`'s docstring).
- **RED:** not a test item — the instrument is the landing-time fact checks
  listed under Instrument.
- **GREEN:** the checks pass against the landed tree.
- **Tier marks:** the item authors no test; instrument class = recorded fact
  check (grep + `git diff` reads + the items-1/2 blocked-loader runs as
  runtime proof), evidence recorded in the issue's landing notes.
- **Instrument:** `git -C snea-lib diff 480b585..HEAD --stat` +
  targeted diff reads; `grep -rn "forward_tables\|reversed_rules"
  snea-lib/src/snea_lib/derivation/{engine,inverse}.py` (expect only
  evidence-class dispositions, no imports/reads on determination paths);
  the anchor-field read on the new law records.

## 4. Dependency order

Item 1 first: the daughter-leg laws and the derivation surface are the
foundation — every later item's rule-derived runs consume them. Item 2 next:
inversion inverts the law records Item 1 produced. Item 3 next: the confined
contract is only well-formed once the corrected determinations derive (Items
1–2 set which inputs are outside the confined domain). Item 4 next: the
oracles assert the engine outputs Items 1–2 produce. Item 5 last: the
structural checks verify the landed whole (diff and grep run against the
complete change). No cycles.

## 5. Traceability

| Item | SC(s) |
|------|-------|
| Item 1 | SC-1 |
| Item 2 | SC-2 |
| Item 3 | SC-6 |
| Item 4 | SC-4 |
| Item 5 | SC-3, SC-5 |

Every SC covered; no orphan in either direction.

## 6. Verification summary

- Authored tests (all run in the default gate, seconds-scale): Item 1's
  blocked-loader derivation test, Item 2's blocked-loader inversion test
  (`regression`); Item 3's revised confined-contract tests (`regression`);
  Item 4's anchored oracle fixtures (`smoke`).
- Item 5 verifies through recorded fact checks (grep, diff reads,
  anchor-field reads) plus the items-1/2 blocked-loader runs as runtime
  proof — evidence recorded in the issue's landing notes; the item authors
  no test.
- Cycle-time runs: the default gate `uv run pytest snea-lib/test -q` after
  each item (parent toolchain); PR-check-time: no separate tier exists for
  this change — everything above is default-gate.
- Scratch observation stays `ephemeral` (never committed as a test file).

## 7. Status boundary

No STATUS fields or completion markers in this body; implementation state
lives in the pipeline.

*Co-authored with AI: OpenCode (ollama-cloud/glm-5.3-flash)*
