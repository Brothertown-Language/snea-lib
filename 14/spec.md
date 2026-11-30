# [SPEC] Rule-generative derivation — the sound-change laws produce the daughter reflexes; the correspondence tables retire to evidence-of-record

## 1. Intent and executive summary

**Problem Statement.** The sound-change determinations the library produces are
not produced by the rules: for the corrected determinations, the engine's laws
of record omit the daughter legs — law-22/23's law records state the PA→PEA leg
only ("PA *hč, *ʔč > PEA *hč") while the daughter reflex rides
`forward_tables.yaml` (the chart transcription, "the paper's Tables 1-3
correspondence cells") and the hand-maintained `reversed_rules.yaml` inverses.
The Cunningham corrections (2026-11-13) landed as **table-cell edits** (rows
22/23 `hsh`→`hc`/`hs`; `inv-Mp-hsh` rescoped with hand-added `inv-Mp-hc`/
`inv-Mp-hs`; the WP withdrawal notes) — the corrected results were installed
into static records, not produced by rules. The derivation engine's
conservative fallback ("where no stated law gives a reflex, the value carries
and flags") leaves determinations table-driven, and the inverse chain patches
with cognate-intersection resolution over table candidate sets — machinery
that exists to compensate for facts the rules never stated.

**Root Cause / Motivation.** The v1 architecture (snea-lib#2) recorded
correspondences as data and consulted them; key daughter-leg determinations
were left unruled (the exemplar: rows 22/23's law stops at PA→PEA), so every
correction of record lands as
hand-edited "rule-data lockstep" (snea-lib#8's discipline, enforced against
the chart by the parent's `test_rule_data_lockstep.py`), and the ambiguity
machinery grows from unclassed facts the chart merged. The defect is the
methodology: a correction to a determination belongs *in the rules that
produce the determination*.

**Approach Chosen.** Rule-generative derivation: the laws of record are
completed over the chain (the corrected determinations' daughter legs carry
law records with process, environment, ordering, and authority+date anchors),
the engine derives daughter forms by law application, the inverse chain
inverts the laws, and the correspondence tables retire to evidence-of-record
— consumed as oracles (expected results), never as production inputs. The
2026-11-13 corrections of record land as law reformulations whose application
reproduces the linguist's expected results, verified by standing oracle tests.

**Alternatives Considered & Why Discarded.**
- *Tables + provenance classes* (keep the tables, class attestation vs fill):
  discarded — the developer ruling rejects a static recorded table or coded
  fact set as the mechanism; corrections would remain hand-edits to facts
  with classes wrapped around them.
- *Rules for new corrections only; tables grandfathered*: discarded — leaves
  the defective path in production; two mechanisms for one job.
- *Statistical/derived-by-corpus methods*: discarded — determinations of
  record require deterministic, anchorable rule application; the outputs are
  scholarly determinations, not inference products.

**Key Design Decisions.**
- The law record is the correction landing surface: a correction of record
  reformulates the applicable law(s) (statement, environment, ordering) with
  its authority+date anchor on the law record; determinations never land as
  table edits or code branches.
- The chart of record (the parent continuum record) retires to oracle: its
  expected results anchor standing tests; the table transcription remains
  evidence data, not an engine input on the production path.
- The inverse chain derives candidates by inverting the laws; genuine
  homophony stays flagged; lookup-based candidate sets leave the production
  path.
- The conservative discipline survives *confined*: where no law is stated
  and no attestation exists, the value gap-marks/flags (never invents) — it
  is no longer the channel a determination rides.

**User Intent / Original Prompt.** Developer statements, 2026-11-30 session
(snea-phonetics#244 review), quoted verbatim:
1. "these are corrections to your methodology? or to a static coded table?"
2. "so you have bypassed fixing your bad methodology. file a spec about this."
3. "the RULES for sound changes need to produce the correct output forms
   without regard to some static recorded table or coded set of facts."
4. "the cunningham corrections are to be taken as linguist providing the
   expected correct result where your result was produced using a defective
   methodology."

Observed failures (verified this session):
- O-1: the correction landing (snea-lib caad08b4, branch
  `244-corrections-lockstep-data`, merged via snea-lib#13) edited
  `forward_tables.yaml` rows 22/23 and `reversed_rules.yaml` entries; no law
  of record changed.
- O-2: `forward_laws.yaml` laws 22/23 state the PA→PEA leg only ("PA *hč,
  *ʔč > PEA *hč"); no law produces the daughter reflex (Mp hc/hs).
- O-3: `inverse.py` derives candidate sets from `reversed_rules.yaml`
  ("merger inversion as candidate sets, resolution by cognate intersection").
- O-4: the engine's conservative fallback carries table/chart values where no
  law applies ("the value carries and flags"), making the table the
  production channel for determinations.
- O-5: the parent consumes `forward_tables.yaml` on its cognate-join path
  (`src/cognate_join/join.py` reads the tables twice) and enforces
  table↔chart parity (`test/test_rule_data_lockstep.py`, LD-4) — the
  lockstep discipline exists to keep hand-edited facts glued to the chart.

## 2. Not Included

- The parent-repository consumers of the correspondence tables — the
  cognate-join path (`src/cognate_join/join.py`, two table reads) — are a
  parent-repo surface: their disposition rides a parent-side follow-up keyed
  to this spec (recorded in the issue), not a change under this spec. The
  parent-repository surfaces otherwise (the continuum chart stays the
  evidence-of-record where it is; the papers' derivation records ride
  existing pipelines; no parent file changes in this spec).
- The correction-content tickets (snea-phonetics#175 Law-20 row, #176
  adjustment set 2): this spec owns the landing methodology; their content
  lands through it once approved, not in this change.
- snea-lib#9's deterministic-application retirement (Law 13/16 noted-not-
  applied): related mechanism work; disposition rides the developer's
  direction (its grounds are subsumed by this spec's R-1/R-2).
- The composition subsystem's segment-class condition evaluation
  (`composition.py`'s Condition fields — morphology, not correspondence
  facts): untouched; the ruling targets sound-change determinations.
- The notation/normalization machinery (`bl_ipa`, `notation.py`): untouched.
- Re-recording the chart of record: the parent continuum record stands as-is.

## 3. Requirements

- **R-1** — The engine SHALL derive the corrected determinations of record by
  law application: for the 2026-11-13 correction set (rows 22/23: PA *hč/*ʔč →
  PEA *hč → the Mohegan-Pequot (Mp) daughter reflex `hc`; PA *hs/*ʔs → PEA
  *hs → Mp `hs`; the š-side hC cluster rows → Mp `hsh`), the laws of record
  SHALL carry the daughter-leg law records (process, environment, ordering)
  whose application produces the linguist's corrected reflexes. The
  conservative carry-and-flag discipline SHALL remain only where
  no law is stated and the record carries no attestation — never as the
  production channel for a determination the rules own.
- **R-2** — A correction of record SHALL land as a reformulation of the
  applicable law(s) of record, carrying the correction's authority+date anchor
  on the law record. The correspondence tables SHALL NOT be a correction
  landing surface, and the engine or rule code SHALL carry no branching keyed
  to row ids, chart cells, or individual forms that fakes a derived outcome
  (no special-case exceptions).
- **R-3** — The production path SHALL consume no correspondence-table content
  for determining forms: within this repository, `forward_tables.yaml` and
  `reversed_rules.yaml` SHALL retire from the derivation's production inputs,
  remaining as evidence-of-record/oracle data. The rules-package exports'
  remaining in-repository consumers SHALL have their consumption
  dispositioned (rule-derived where it determines forms, evidence-classed
  where it reports or calibrates), each disposition recorded.
- **R-4** — The inverse chain SHALL derive its candidate sets by inverting the
  laws of record; the hand-maintained reverse-lookup entries (`inv-*`) SHALL
  retire from the production path, and ambiguity resolution SHALL operate on
  rule-derived candidates (genuine homophony or undetermination stays flagged;
  cognate intersection MAY remain as an advisory calibration comparison, not
  a resolution oracle on the production path).
- **R-5** — The linguist's expected results SHALL hold as standing oracle
  assertions over rule-derived outputs: the 2026-11-13 corrections-of-record
  (rows 22/23 hc/hs + the affected reversed determinations) ride as anchored
  fixtures (each citing its chart-of-record authority and edition) asserted
  against engine-derived outputs in the default test suite.

## 4. Success criteria

| ID | Criterion | Class | Instrument |
|----|-----------|-------|------------|
| SC-1 | The engine derives Mp hc and Mp hs for the rows-22/23 chain inputs by law application alone, with correspondence-table access blocked during derivation | behavioral | pytest (snea-lib default suite): run the forward engine on the recorded exemplar inputs with the table loader patched to raise on any correspondence-table read; assert the derived reflexes equal the corrections-of-record |
| SC-2 | The inverse chain produces rule-derived candidates for the corrected reflexes (hsh → the š-side rows only; hc/hs → their PA rows) without consulting `reversed_rules.yaml` | behavioral | pytest (default suite): run the inverse engine with the reverse-lookup loader patched to raise; assert the candidate sets equal the rule-derived expected sets |
| SC-3 | The 2026-11-13 corrections of record are law-of-record state: laws 22/23's daughter legs carry reformulated law records with authority+date anchors; the landing diff touches no correspondence-table cell for these determinations; no special-case branch keyed to row/form exists in the engine or rule code | structural | git diff of the landing + grep over the engine/rule modules for row-id/cell-keyed branching; read the law records' anchor fields |
| SC-4 | The corrections-of-record oracle assertions hold over engine-derived outputs in the default suite (anchored fixtures citing chart-of-record authority + edition) | behavioral | pytest (default suite): the oracle test file green, each fixture carrying its authority+edition anchor |
| SC-5 | The production path consumes no correspondence-table content for form determination | structural | this repository's engine/inverse/composition production modules' imports and call graphs carry no `forward_tables`/`reversed_rules` consumption on determination paths (grep + the SC-1/SC-2 blocked-loader runs as runtime proof); each remaining in-repository consumer's disposition recorded |
| SC-6 | The conservative fallback and the ambiguity flag survive confined: with the correction-set determinations excluded, inputs with no stated law and no attestation gap-mark/flag (never invent), and homophony inputs keep multi-member flagged candidate sets over rule-derived runs | behavioral | pytest (default suite): the confined-domain fixtures derive gap-marked/flagged outputs (the retained fallback exercised and asserted — the `test_lawless_carry.py`/`test_conservative_discipline.py` expectations revised to the confined contract, green), and homophony fixtures keep multi-member flagged candidates over the SC-2 rule-derived runs |

## 5. Dependencies

| Reference | Relationship | Status |
|-----------|--------------|--------|
| snea-lib#2 (v1 derivation modules spec) | the architecture of record being partially retired — its rule-data/lookup aspects are superseded by this spec's R-3/R-4 | satisfied (exists; the supersession record lives here) |
| snea-lib#9 (deterministic law application) | related mechanism work; its grounds are subsumed by R-1/R-2 — disposition pending developer direction | open |
| snea-lib#8 (rule-data lockstep with the corrected chart) | its lockstep-editing discipline is superseded as the correction landing path by R-2; its content (Law-20 triad, hc/hs, Fielding discount) lands through this spec's methodology once approved | open |
| snea-phonetics#244 (the landing that exposed the defect) | provenance: the correction set and its tables-edit landing | delivered and merged — snea-phonetics#245 merged 2026-11-30T19:50:17Z; snea-phonetics#244 closed by the merge |
| snea-phonetics#175, #176 (correction content tickets) | content lands through this methodology after content approval | open |
| `docs/research/pa-pea-psnea-sound-continuum.md` (parent chart of record) | the oracle's authority — fixtures cite it; file unchanged | satisfied |

## 6. Traceability

| Requirement | SCs |
|-------------|-----|
| R-1 | SC-1, SC-3, SC-4, SC-6 |
| R-2 | SC-3 |
| R-3 | SC-1, SC-2, SC-5 |
| R-4 | SC-2, SC-5, SC-6 |
| R-5 | SC-4 |

## 7. Documentation Sources

| Source | Type | Location | Verification |
|--------|------|----------|--------------|
| Developer statements (4 quoted) | session | 2026-11-30, snea-phonetics#244 review session | quoted verbatim in §1 |
| The correction landing diff | code | snea-lib caad08b4 (`git show`) | read: forward_tables rows 22/23 + reversed entries edited; no law record changed |
| `forward_laws.yaml` laws 22/23 | code | snea-lib `src/snea_lib/derivation/rules/forward_laws.yaml`, `engine_id: law-22`/`law-23` | read: "PA → PEA" stage statements only; no daughter-leg law |
| `engine.py` production path | code | snea-lib `src/snea_lib/derivation/engine.py` | read: laws dispatch from `forward_laws.yaml`; carry-and-flag fallback stated |
| `inverse.py` inversion path | code | snea-lib `src/snea_lib/derivation/inverse.py` | read: candidate sets from `reversed_rules.yaml`; cognate-intersection resolution |
| `forward_tables.yaml` identity + consumers | code | snea-lib `rules/__init__.py` ("the paper's Tables 1-3 correspondence cells"); parent `src/cognate_join/join.py` (2 reads) | grep: both repos' src/test |
| Lockstep enforcement | code | parent `test/test_rule_data_lockstep.py` (LD-4) | grep: table↔chart parity checks |
| Chart of record | record | `docs/research/pa-pea-psnea-sound-continuum.md` Table 1 rows 22/23 (hc/hs, 2026-11-13 anchors) | read |

## 8. Cost Frame

- **SC-1/SC-2/SC-4/SC-6** (behavioral, suite-level): acting — the standing suite
  runs (~minutes locally on every change); skipping — a defective
  determination ships silently into every paper the chain feeds, or the
  retained fallback/flag behavior is silently deleted.
- **SC-3** (structural, at landing): acting — landing-time inspection
  (minutes); skipping — the methodology defect silently regresses on the next
  correction.
- **SC-5** (structural, + after engine changes): acting — grep + blocked-loader
  runs per change; skipping — table consultation creeps back through new
  consumer code.

## 9. Edge cases

- **Condition:** a daughter reflex with no stated law and no attestation.
  **Expected behavior:** the conservative fallback gap-marks/flags (never
  invents) — unchanged from the recorded never-invent discipline.
  **Resolution:** R-1's confinement clause; SC-6's instrument asserts the
  retained path over its confined domain.
- **Condition:** a contested or "probable" law (e.g., law-24's "probable per
  the record"). **Expected behavior:** the law record carries the recorded
  contest state; derivation applies it as stated and the trace entry carries
  the record's qualifier — no silent hardening of a probable statement.
- **Condition:** withdrawn evidence (the WP column, correction 6).
  **Expected behavior:** withdrawn columns never constrain rule calibration
  or oracles; no rule reformulation cites withdrawn evidence for a
  determination.
- **Condition:** genuine homophony after rule inversion.
  **Expected behavior:** the candidate set stays multi-member and flagged;
  no lookup resolves it silently.
  **Resolution:** R-4's parenthetical; SC-6's instrument asserts the flagged
  multi-member shape over the SC-2 rule-derived runs.
- **Condition:** a consumer outside the engine needs a reflex value.
  **Expected behavior:** it consumes the engine's derived output (or the
  evidence-classed record) — never the correspondence table directly; R-3's
  disposition covers each consumer.

## 10. Completion gate

Every success criterion passes before the deliverable is complete; partial
implementation is not permitted.

*Co-authored with AI: OpenCode (ollama-cloud/glm-5.3-flash)*
