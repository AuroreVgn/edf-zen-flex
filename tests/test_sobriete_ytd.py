"""Tests du cumul Sobriété confirmé depuis le début de l'année."""

from datetime import date

from custom_components.edf_zen_flex.model import annual_summary
from custom_components.edf_zen_flex.sensor import SENSORS, ZenSensor


class _Coordinator:
    def __init__(self, data):
        self._data = data

    def snapshot(self):
        return self._data


class _SensorStub:
    key = "sobriete_year_to_date"

    def __init__(self, data):
        self.coordinator = _Coordinator(data)


def _sensor_ytd(data):
    return ZenSensor.native_value.fget(_SensorStub(data))


def test_ytd_counts_only_confirmed_days_and_survives_incomplete_history():
    history = {
        "2027-01-01": {"status": "sobriete", "confirmed": True},
        "2027-01-02": {"status": "eco", "confirmed": True},
        "2027-01-03": {"status": "sobriete", "confirmed": False},
    }

    result = annual_summary(
        history,
        date(2027, 1, 3),
        {"baseline_enabled": False},
    )

    assert result["sobriete_confirmed_minimum"] == 1
    assert result["sobriete_consumed"] is None
    assert result["history_quality"] == "incomplet"
    assert result["missing_days"] == 1


def test_ytd_includes_explicit_baseline_but_not_forecasts():
    history = {
        "2027-01-06": {"status": "sobriete", "confirmed": True},
        "2027-01-07": {"status": "sobriete", "confirmed": False},
    }
    settings = {
        "baseline_enabled": True,
        "baseline_date": "2027-01-05",
        "baseline_count": 2,
        "baseline_bonus_count": 0,
    }

    result = annual_summary(history, date(2027, 1, 10), settings)

    assert result["sobriete_confirmed_minimum"] == 3
    assert result["baseline_active"] is True
    assert result["baseline_count"] == 2
    assert result["sobriete_consumed"] is None


def test_ytd_current_complete_eco_day_is_zero():
    history = {"2027-01-01": {"status": "eco", "confirmed": True}}

    result = annual_summary(
        history,
        date(2027, 1, 1),
        {"baseline_enabled": False},
    )

    assert result["sobriete_confirmed_minimum"] == 0
    assert result["sobriete_consumed"] == 0
    assert result["history_quality"] == "complet"


def test_ytd_sensor_uses_existing_confirmed_minimum():
    assert _sensor_ytd({"sobriete_confirmed_minimum": 3}) == 3


def test_ytd_sensor_is_registered():
    assert (
        "sobriete_year_to_date",
        "Jours Sobriété depuis le 1er janvier",
    ) in SENSORS
