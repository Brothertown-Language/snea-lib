# SPDX-FileCopyrightText: 2026 Michael Conrad
# SPDX-License-Identifier: MIT
"""Cross-verification surface vectors (snea-lib#2, SC-L17).

The library exposes the forward/inverse comparison so a consumer marks a
forward PSNEA confirmed (inside its cognates' inverse intersection) or
flagged (outside); the library performs the set comparison. Vectors on
rule-data-derived fixture sets.

Co-authored with AI: OpenCode (huggingface/zai-org/GLM-5.3-Flash)
"""

import pytest

from snea_lib.derivation.cross_verify import CrossVerifier
from snea_lib.derivation.engine import ChainEngine, ChainInput
from snea_lib.derivation.inverse import DaughterForm, InversionEngine
from snea_lib.derivation.rules import load_rules


@pytest.fixture()
def verifier() -> CrossVerifier:
    rules = load_rules()
    forward = ChainEngine(rules)
    inverse = InversionEngine(rules)
    return CrossVerifier(forward, inverse)


def test_law_inversion_confirmed_inside_intersection(verifier: CrossVerifier) -> None:
    # law-22's leg: the forward PSNEA *hč sits inside the Mp hc cognate's
    # law-inverted candidates
    verdict = verifier.verify(
        ChainInput(form="*hč", stage="PSNEA"),
        (DaughterForm(daughter="Mp", tokens=("hc",)),),
    )
    assert verdict.per_segment[0].verdict == "confirmed"
    assert verifier.verdict(verdict) == "confirmed"


def test_flagged_outside_intersection(verifier: CrossVerifier) -> None:
    # a forward form whose segment sits outside its cognate's law-inverted
    # candidates marks flagged: *hs is not among law-11's š-side set
    verdict = verifier.verify(
        ChainInput(form="*hs", stage="PSNEA"),
        (DaughterForm(daughter="Mp", tokens=("hsh",)),),
    )
    assert verdict.per_segment[0].verdict == "flagged"
    assert verdict.per_segment[0].note
    assert verifier.verdict(verdict) == "flagged"


def test_two_cognate_intersection(verifier: CrossVerifier) -> None:
    verdict = verifier.verify(
        ChainInput(form="*hs", stage="PSNEA"),
        (
            DaughterForm(daughter="Mp", tokens=("hs",)),
            DaughterForm(daughter="Mp", tokens=("hs",)),
        ),
    )
    # the *hs reading sits inside the two-cognate intersection of law-23's
    # law-inverted candidates
    assert verdict.per_segment[0].verdict == "confirmed"
    assert verifier.verdict(verdict) == "confirmed"