# SPDX-FileCopyrightText: 2026 Michael Conrad
# SPDX-License-Identifier: MIT
"""Inverse-subsystem vectors (snea-lib#2, SC-L6; re-worked by snea-lib#14).

Inverse mechanics per the recorded reconciliations: merger→candidate-set
inversion, intersection resolution, tie-breaker order, confined gap-marking.
Vectors from the laws of record (``daughter_legs`` + ``pa_inputs``) — the
correspondence tables retired to evidence-of-record (snea-lib#14 R-3/R-4).
"""

import pytest

from snea_lib.derivation.inverse import (
    CalibrationInversion,
    DaughterForm,
    InversionEngine,
)
from snea_lib.derivation.rules import load_rules


@pytest.fixture()
def engine() -> InversionEngine:
    return InversionEngine(load_rules())


def test_law_inversion_is_a_set(engine: InversionEngine) -> None:
    # law-22's leg: Mp hc inverts to the row's PA inputs (the *ʔč variant
    # and the *hč source ride one law) — a candidate set, never a guess
    result = engine.invert(DaughterForm(daughter="Mp", tokens=("hc",)))
    assert result.candidate_sets == (("*hč", "*ʔč"),)
    # law-11's leg: Mp hsh inverts to the š-side rows only (the recorded
    # order from the law statement)
    result = engine.invert(DaughterForm(daughter="Mp", tokens=("hsh",)))
    assert result.candidate_sets == (("*ʔl", "*nθ", "*hθ", "*hl", "*ʔθ"),)


def test_law_inversion_trace_carries_anchor(engine: InversionEngine) -> None:
    result = engine.invert(DaughterForm(daughter="Mp", tokens=("hc",)))
    assert len(result.trace) == 1
    assert result.trace[0].law_id == "law-22"
    assert "pa-pea-psnea-sound-continuum" in result.trace[0].cite


def test_confined_gap_never_filled(engine: InversionEngine) -> None:
    # no stated leg inverts the token: the loud confined gap — never a
    # lookup fill (snea-lib#14 R-1/R-4)
    with pytest.raises(ValueError, match="no stated daughter leg"):
        engine.invert(DaughterForm(daughter="Mp", tokens=("m",)))


def test_intersection_resolution_contested_by_law(engine: InversionEngine) -> None:
    # two cognates agree on the daughter token, but the law of record gives
    # two PA alternants (the *hč source and the *ʔč variant) with no ladder
    # member equal to the reflex: the selection is contested — referred to
    # the linguist, never averaged (the ladder's step 4)
    result = engine.resolve((
        DaughterForm(daughter="Mp", tokens=("hc",)),
        DaughterForm(daughter="Mp", tokens=("hc",)),
    ))
    first = result.segments[0]
    assert first.value is None
    assert first.contested
    assert first.candidates == ("*hč", "*ʔč")
    assert "step 4" in first.ladder_note


def test_single_source_candidate_set_stands(engine: InversionEngine) -> None:
    # the record's reconciliation step 4: a single-source case keeps its
    # candidate set (the ambiguity stays stated)
    result = engine.resolve((DaughterForm(daughter="Mp", tokens=("hs",)),))
    first = result.segments[0]
    assert first.value is None
    assert first.candidates == ("*hs", "*ʔs")
    assert "candidate-set-standing" in [f.id for f in result.flags]


def test_tie_breaker_order(engine: InversionEngine) -> None:
    # step 1: weighted majority — the give case (the B1 grounding: the
    # Y-complex reflex at ~0.24 vs the Narragansett n at ~0.11 → y selected,
    # the displaced alternant recorded)
    sel = engine.tie_break(
        ("y", "n"),
        weights={"y": 0.24, "n": 0.11},
    )
    assert sel.value == "y"
    assert sel.displaced == ("n",)

    # step 2: attestation density — a weights tie resolves on density
    sel = engine.tie_break(
        ("a", "b"),
        weights={"a": 0.10, "b": 0.10},
        densities={"a": 1, "b": 3},
    )
    assert sel.value == "b"

    # step 3: conservative retention — still tied, the PSNEA value carried
    # (the equal-weight counterfactual's **wīpītar-type recorded resolution)
    sel = engine.tie_break(
        ("y", "n", "r"),
        weights={"y": 0.10, "n": 0.10, "r": 0.10},
        psnea_value="r",
    )
    assert sel.value == "r"

    # step 4: contested — referred to the linguist, never averaged
    sel = engine.tie_break(("a", "b"), weights={"a": 0.0, "b": 0.0})
    assert sel.contested
    assert sel.value is None


def test_confined_gap_daughter_without_legs(engine: InversionEngine) -> None:
    # a daughter with no stated legs at all (Ms has none in the current law
    # set): the loud confined gap — never a lookup fill (snea-lib#14 R-1)
    with pytest.raises(ValueError, match="no stated daughter leg"):
        engine.invert(DaughterForm(daughter="Ms", tokens=("i",)))


def test_edwards_calibration_never_sources(engine: InversionEngine) -> None:
    # the Mh (Edwards) layer: corroboration-only — no PSNEA candidate sets
    result = engine.invert_calibration(DaughterForm(daughter="Mh", tokens=("mp",)))
    assert isinstance(result, CalibrationInversion)
    assert result.marker == "corroboration-only"