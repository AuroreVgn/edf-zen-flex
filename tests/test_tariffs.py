"""Regression tests for the public EDF Zen Flex tariff parser."""

import pytest

from custom_components.edf_zen_flex.model import (
    REFERENCE_SOURCE,
    TARIFF_KEYS,
)
from custom_components.edf_zen_flex.tariffs import (
    normal,
    parse_published_tariffs,
)


def _html(
    prices="0,1579 0,2065 0,1296 0,1536",
    effective="1 janvier 2027",
):
    values = prices.split()
    names = (
        "Option Flex (TTC)",
        "A",
        "B",
        "Heures creuses jour éco",
        "Heures pleines jour éco",
        "Heures creuses jour sobriété",
        "Heures pleines jour sobriété",
    )
    headers = "".join(f"<th>{name}</th>" for name in names)
    cells = "".join(
        f"<td>{value}</td>" for value in ("6", "x", "x", *values)
    )
    return (
        f'<table class="edf-gp-zenweflex__table"><tr>{headers}</tr>'
        f"<tr>{cells}</tr></table>"
        f"<p>Prix applicable à compter du {effective} pour toute nouvelle "
        "souscription</p>"
    )


def test_normal_removes_accents_and_collapses_whitespace():
    assert normal("  Heures   ÉCO  ") == "heures eco"


def test_parse_published_tariffs_returns_values_and_unconfirmed_state():
    result = parse_published_tariffs(_html())
    assert tuple(key for key in TARIFF_KEYS if key in result) == TARIFF_KEYS
    assert result["tariff_date"] == "2027-01-01"
    assert result["tariff_source"] == REFERENCE_SOURCE
    assert result["tariffs_confirmed"] is False


def test_parser_rejects_missing_or_ambiguous_table():
    with pytest.raises(ValueError, match="absente ou ambiguë"):
        parse_published_tariffs("<html></html>")


def test_parser_rejects_invalid_prices():
    with pytest.raises(ValueError, match="Prix EDF non reconnus"):
        parse_published_tariffs(_html(prices="0,15 invalid 0,12 0,15"))
