# snea-lib#17 — the defective-by-default mandate for pre-provided OCR text layers.
#
# Standing enforcement check:
#   1. asserts the AGENTS.md clause presence (SC-1's behavioral backstop);
#   2. fails on a synthetic undisclosed registration fixture sourced from a
#      pre-provided layer; passes the disclosed form (SC-4).
#
# Class facts of record (spec §1, §9): pre-provided-layer source set =
# publisher/vendor/digitizing-service OCR and extraction derivatives
# (`pdftotext`-of-text-layer products; vendor-supplied djvu/.txt text);
# born-digital layers are out of class; a literature-level observation
# (the forward_laws class) is out of the disclosure class.
#
# Co-authored with AI: OpenCode (huggingface/zai-org/GLM-5.3-Flash)

from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent

#: The pre-provided-layer source registered in the rule data of record
#: (spec §1: `reversed_rules.yaml` `source_registry`, the P&S row).
PRE_PROVIDED_LAYER_SOURCES = {"prince-speck-1904"}

#: The registration-row files the sweep covers (SC-3's instrument surface).
RULE_DATA_ROWS = sorted(REPO_ROOT.glob("src/snea_lib/derivation/rules/*.yaml"))

DISCLOSURE_FIELD = "provenance_disclosure"

AGENTS_MD = REPO_ROOT / "AGENTS.md"

#: Fragments the enforced clause must carry (SC-1's clause components).
AGENTS_CLAUSE_FRAGMENTS = [
    "defective by default",  # the never-verified-without-receipt rule's class definition
    "never verified evidence",  # the receipt rule
    "born-digital",  # the class boundary
    "Preventive + discovery-time duty",  # the duty
]


def test_agents_md_carries_the_mandate_clause():
    text = AGENTS_MD.read_text()
    assert "## Defective-by-default" in text, "the standing section header is absent"
    for fragment in AGENTS_CLAUSE_FRAGMENTS:
        assert fragment in text, f"clause component missing: {fragment!r}"


def test_rule_data_preprovided_rows_carry_the_disclosure_field():
    for path in RULE_DATA_ROWS:
        data = yaml.safe_load(path.read_text())
        if not data or "source_registry" not in data:
            continue
        for row in data["source_registry"]:
            source = row.get("source", "")
            if source in PRE_PROVIDED_LAYER_SOURCES:
                assert DISCLOSURE_FIELD in row, (
                    f"{path.name}: pre-provided-layer source {source!r} "
                    f"carries no {DISCLOSURE_FIELD!r} disclosure field"
                )


def _fixture_path(tmp_path, disclosed):
    row = {
        "source": "prince-speck-1904",
        "daughter": "Mp",
        "card_ref": "synthetic fixture (snea-lib#17)",
    }
    if disclosed:
        row[DISCLOSURE_FIELD] = "pre-provided-layer source — unverified provenance"
    p = tmp_path / ("disclosed.yaml" if disclosed else "undisclosed.yaml")
    p.write_text(yaml.safe_dump({"source_registry": [row]}))
    return p


def _undisclosed_rows(path):
    """The check's fixture predicate: pre-provided-layer rows missing the disclosure."""
    found = []
    data = yaml.safe_load(path.read_text())
    for row in (data or {}).get("source_registry", []):
        if row.get("source", "") in PRE_PROVIDED_LAYER_SOURCES and DISCLOSURE_FIELD not in row:
            found.append(row["source"])
    return found


def test_synthetic_undisclosed_fixture_fails(tmp_path):
    p = _fixture_path(tmp_path, disclosed=False)
    assert _undisclosed_rows(p) == ["prince-speck-1904"], (
        "the undisclosed pre-provided-layer fixture must be detected"
    )


def test_synthetic_disclosed_fixture_passes(tmp_path):
    p = _fixture_path(tmp_path, disclosed=True)
    assert _undisclosed_rows(p) == [], (
        "the disclosed fixture must pass the detector"
    )
