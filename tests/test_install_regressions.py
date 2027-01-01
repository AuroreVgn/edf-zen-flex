"""Regressions reproduced during the 2027-01-01 HA installation."""

from datetime import date

import pytest

from custom_components.edf_zen_flex.api import fetch, parse_payload
from custom_components.edf_zen_flex.const import URL
from custom_components.edf_zen_flex.model import REFERENCE_SOURCE
from custom_components.edf_zen_flex.tariffs import parse_published_tariffs


def test_bonus_alias_and_unknown_values_fail_closed():
    bonus = parse_payload(
        {
            "couleurJourJ": "ZENF_BONUS",
            "couleurJourJ1": "ZENF_BONIF",
        }
    )
    assert bonus["today"]["status"] == "bonus"
    assert bonus["tomorrow"]["status"] == "bonus"

    unknown = parse_payload(
        {"couleurJourJ": "NOUVEAU_CODE", "couleurJourJ1": "NON_DETERMINE"}
    )
    assert unknown["today"]["status"] is None
    assert unknown["today"]["status"] != "eco"
    assert unknown["tomorrow"]["status"] is None
    assert unknown["tomorrow"]["raw"] == "NON_DETERMINE"


class _FakeResponse:
    def raise_for_status(self):
        return None

    async def json(self, content_type=None):
        assert content_type is None
        return {"couleurJourJ": "RAS", "couleurJourJ1": "NON_DETERMINE"}


class _FakeRequest:
    async def __aenter__(self):
        return _FakeResponse()

    async def __aexit__(self, exc_type, exc, traceback):
        return False


class _FakeSession:
    def __init__(self):
        self.calls = []

    def get(self, url, params):
        self.calls.append((url, params))
        return _FakeRequest()


@pytest.mark.asyncio
async def test_fetch_uses_iso_date_and_required_commerce_parameter():
    session = _FakeSession()
    result = await fetch(session, date(2027, 1, 1))

    assert session.calls == [
        (
            URL,
            {
                "dateRelevant": "2027-01-01",
                "urlPlaasmaCommerce": "https://api-commerce.edf.fr",
            },
        )
    ]
    assert result["today"]["status"] == "eco"
    assert result["tomorrow"]["status"] is None


def _current_edf_html():
    headers = (
        "Option Flex (TTC)",
        "Puissance souscrite(kVA)",
        "Abonnement mensuel(€/mois)",
        "Prix du kWh(€/kWh)",
        "Heures Creuses Jour Éco",
        "Heures Pleines Jour Éco",
        "Heures Creuses Jour Sobriété",
        "Heures Pleines Jour Sobriété",
    )
    header_html = "".join(f"<th>{value}</th>" for value in headers)
    first_row = "".join(
        f"<td>{value}</td>"
        for value in ("6", "15,86", "0,1595", "0,2142", "0,2142", "0,7467")
    )
    other_row = "<tr><td>9</td><td>19,88</td></tr>"
    return (
        f'<table class="edf-gp-zenweflex__table"><tr>{header_html}</tr>'
        f"<tr>{first_row}</tr>{other_row}</table>"
        "<p>Prix applicable à compter du 15 septembre 2026 pour toute "
        "nouvelle souscription</p>"
    )


def test_current_edf_rowspan_structure_is_supported():
    result = parse_published_tariffs(_current_edf_html())

    assert result == {
        "eco_hc": 0.1595,
        "eco_hp": 0.2142,
        "sobriete_hc": 0.2142,
        "sobriete_hp": 0.7467,
        "tariff_date": "2026-09-15",
        "tariff_source": REFERENCE_SOURCE,
        "tariffs_confirmed": False,
    }


def test_current_structure_rejects_ambiguous_price_rows():
    duplicate = (
        "<tr><td>6</td><td>15,86</td><td>0,1595</td><td>0,2142</td>"
        "<td>0,2142</td><td>0,7467</td></tr>"
    )
    html = _current_edf_html().replace("</table>", duplicate + "</table>", 1)

    with pytest.raises(ValueError, match="Ligne tarifaire EDF non reconnue"):
        parse_published_tariffs(html)


def test_current_structure_rejects_incomplete_prices():
    html = _current_edf_html().replace(
        "<td>0,7467</td>",
        "<td>inconnu</td>",
        1,
    )

    with pytest.raises(ValueError, match="Prix EDF non reconnus"):
        parse_published_tariffs(html)
