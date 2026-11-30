# SPDX-FileCopyrightText: 2026 Michael Conrad
# SPDX-License-Identifier: MIT
"""Rule-generative derivation tests (snea-lib#14, SC-1..SC-4).

The derivation engine derives the corrected determinations of record by law
application alone — the correspondence tables (`forward_tables.yaml`,
`reversed_rules.yaml`) are evidence-of-record/oracle data, never production
inputs. Every test here runs the engine under a blocked-table configuration:
any correspondence-table read raises, proving the rule-derived path.

The cluster exemplars are segmental (they exercise a recorded chart row's
correspondence, e.g. Table 1 rows 22/23); they are not lexeme attestations.

Marked tiers (test-discipline card): `regression` — the derivation and
inversion proofs (default gate); `smoke` — the standing oracle fixtures
(default always-run).
"""

from typing import Any

import pytest

from snea_lib.derivation.engine import ChainEngine, ChainInput
from snea_lib.derivation.inverse import DaughterForm, InversionEngine
from snea_lib.derivation.rules import load_rules


class _BlockedTable:
    """A correspondence-table stand-in that raises on any access — the
    blocked-loader instrument (SC-1/SC-2's runtime proof)."""

    def __init__(self, name: str) -> None:
        self._name = name

    def _raise(self, key: Any = None) -> Any:
        raise AssertionError(
            f"correspondence table {self._name!r} consulted on the "
            "production path (snea-lib#14: tables are evidence-of-record)"
        )

    def __getitem__(self, key: Any) -> Any:
        return self._raise(key)

    def get(self, key: Any, default: Any = None) -> Any:
        return self._raise(key)

    def __contains__(self, key: object) -> bool:
        return self._raise(key)

    def keys(self) -> Any:
        return self._raise()


def _blocked_rules() -> dict:
    rules = dict(load_rules())
    rules["forward_tables"] = _BlockedTable("forward_tables")
    rules["reversed_rules"] = _BlockedTable("reversed_rules")
    return rules


@pytest.fixture()
def engine() -> ChainEngine:
    """The forward engine with correspondence-table access blocked."""
    return ChainEngine(_blocked_rules())


@pytest.fixture()
def inverse() -> InversionEngine:
    """The inverse engine with reverse-lookup access blocked."""
    return InversionEngine(_blocked_rules())


@pytest.mark.regression  # regression — the SC-1 forward derivation proof
class TestForwardDaughterLegs:
    """SC-1: the rows-22/23 chain derives Mp hc/hs by law application alone."""

    def test_row22_hc_derived(self, engine: ChainEngine) -> None:
        result = engine.derive(ChainInput(form="*hč"))
        assert result.stage_forms.get("Mp") == "hc"

    def test_row23_hs_derived(self, engine: ChainEngine) -> None:
        result = engine.derive(ChainInput(form="*hs"))
        assert result.stage_forms.get("Mp") == "hs"

    def test_row22_glottal_variant_derived(self, engine: ChainEngine) -> None:
        """PA *ʔč rides law-22's PA leg (*ʔč > PEA *hč) then the daughter
        leg — the row's glottal-initial variant derives the same reflex."""
        result = engine.derive(ChainInput(form="*ʔč"))
        assert result.stage_forms.get("Mp") == "hc"

    def test_row23_glottal_variant_derived(self, engine: ChainEngine) -> None:
        result = engine.derive(ChainInput(form="*ʔs"))
        assert result.stage_forms.get("Mp") == "hs"


@pytest.mark.smoke  # smoke — the standing corrections-of-record oracle
class TestCorrectionsOfRecordOracle:
    """SC-4: the 2026-11-13 corrections of record hold as standing oracle
    assertions over engine-derived outputs. Each fixture cites the chart of
    record's authority and edition: Fielding's Sound Change Chart as
    corrected by Dr. Cunningham (correction set dated 2026-11-13), anchored
    to Goddard 1981 §§22/23 — `docs/research/
    pa-pea-psnea-sound-continuum.md` Table 1 + note (a), the parent
    repository's chart of record."""

    AUTHORITY = (
        "Fielding's Sound Change Chart as corrected by Dr. Cunningham "
        "(correction set 2026-11-13); Goddard 1981 §§22-23 (Goddard 1981 "
        "edition); docs/research/pa-pea-psnea-sound-continuum.md Table 1 "
        "rows 22-23 + note (a), the parent record"
    )

    def test_oracle_mp_hc_row22(self, engine: ChainEngine) -> None:
        """Table 1 row 22: PA *hč/*ʔč → PEA *hč → Mp hc — the corrected
        reading (the hsh analogy-fill superseded 2026-11-13)."""
        result = engine.derive(ChainInput(form="*hč"))
        assert result.stage_forms["Mp"] == "hc", f"authority: {self.AUTHORITY}"

    def test_oracle_mp_hs_row23(self, engine: ChainEngine) -> None:
        """Table 1 row 23: PA *hs/*ʔs → PEA *hs → Mp hs — the corrected
        reading."""
        result = engine.derive(ChainInput(form="*hs"))
        assert result.stage_forms["Mp"] == "hs", f"authority: {self.AUTHORITY}"

    def test_oracle_mp_hsh_sha_side(self, engine: ChainEngine) -> None:
        """The š-side rows (PA *ʔθ/*hθ/*hl, *ʔl/*nθ → PEA *hx/*hr → PSNEA
        *hš): the Mp hsh reading stands as charted — the corrections
        superseded the hsh analogy-fill on rows 22/23 only."""
        result = engine.derive(ChainInput(form="*hθ"))
        assert result.stage_forms["Mp"] == "hsh", f"authority: {self.AUTHORITY}"

    def test_oracle_inverted_determinations(self, inverse: InversionEngine) -> None:
        """The corrected readings invert to their PA rows and to no
        others: hc/hs to rows 22/23's inputs; hsh to the š-side rows
        only."""
        assert inverse.invert(
            DaughterForm(daughter="Mp", tokens=("hc",))
        ).candidate_sets == (("*hč", "*ʔč"),)
        assert inverse.invert(
            DaughterForm(daughter="Mp", tokens=("hs",))
        ).candidate_sets == (("*hs", "*ʔs"),)
        assert inverse.invert(
            DaughterForm(daughter="Mp", tokens=("hsh",))
        ).candidate_sets == (("*ʔl", "*nθ", "*hθ", "*hl", "*ʔθ"),)

    """SC-2: the inverse chain's candidate sets invert the laws of record —
    no reversed_rules consultation (blocked at construction here)."""

@pytest.mark.regression  # regression — the SC-2 law-inversion proof
class TestLawInversion:
    """SC-2: the inverse chain's candidate sets invert the laws of record —
    no reversed_rules consultation (blocked at construction here)."""

    def test_hc_inverts_to_its_pa_row(self, inverse: InversionEngine) -> None:
        result = inverse.invert(DaughterForm(daughter="Mp", tokens=("hc",)))
        assert result.candidate_sets == (("*hč", "*ʔč"),)

    def test_hs_inverts_to_its_pa_row(self, inverse: InversionEngine) -> None:
        result = inverse.invert(DaughterForm(daughter="Mp", tokens=("hs",)))
        assert result.candidate_sets == (("*hs", "*ʔs"),)

    def test_hsh_inverts_to_the_sha_side_rows_only(self, inverse: InversionEngine) -> None:
        """The law's own recorded order (law-11 statement: *hr < PA *ʔl, *nθ;
        *hx < PA *hθ, *hl, *ʔθ) — the š-side rows only, never the rows-22/23
        hc/hs readings."""
        result = inverse.invert(DaughterForm(daughter="Mp", tokens=("hsh",)))
        assert result.candidate_sets == (("*ʔl", "*nθ", "*hθ", "*hl", "*ʔθ"),)

    def test_uncovered_token_confined_gap(self, inverse: InversionEngine) -> None:
        """Tokens with no stated leg stay the loud confined gap — never a
        lookup fill (R-1's confinement; the record's never-invent rule)."""
        with pytest.raises(ValueError, match="no stated daughter leg"):
            inverse.invert(DaughterForm(daughter="Mp", tokens=("m",)))
