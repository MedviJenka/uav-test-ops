import pytest
from pydantic import ValidationError

from uav.schemas.checklist import BeforeStartupChecklist
from uav.schemas.takeoff_schema import TakeoffSchema


@pytest.mark.parametrize('altitude', [0, 10, 50])
def test_takeoff_accepts_altitude_within_limits(altitude: int) -> None:
    assert TakeoffSchema(target_altitude=altitude).target_altitude == altitude


@pytest.mark.parametrize('altitude', [-1, 51])
def test_takeoff_rejects_altitude_outside_limits(altitude: int) -> None:
    with pytest.raises(ValidationError):
        TakeoffSchema(target_altitude=altitude)


def test_takeoff_rejects_unknown_fields() -> None:
    with pytest.raises(ValidationError):
        TakeoffSchema(target_altitude=10, speed=5)


def test_startup_checklist_rejects_negative_voltage() -> None:
    with pytest.raises(ValidationError):
        BeforeStartupChecklist(battery_health='healthy', controls='free', voltage=-1.0, amp=1.0)
