import pytest
from cx_core import MediaPlayerController
from cx_core.integration import EventData
from cx_core.integration.zha import ZHAIntegration
from cx_devices.aqara import (
    MFKZQ01LMLightController,
    WXCJKG13LMMediaPlayerController,
    WXKG01LMLightController,
    WXKG11LMRemoteLightController,
    WXKG11LMSensorSwitchLightController,
)


@pytest.mark.parametrize(
    "data, expected_action",
    [
        ({"command": "shake"}, "shake"),
        ({"command": "knock"}, "knock"),
        ({"command": "slide"}, "slide"),
        ({"command": "flip", "args": {"flip_degrees": 90}}, "flip90"),
        ({"command": "flip", "args": {"flip_degrees": 180}}, "flip180"),
        ({"command": "rotate_left"}, "rotate_left"),
        ({"command": "rotate_right"}, "rotate_right"),
    ],
)
def test_zha_action_MFKZQ01LMLightController(
    data: EventData, expected_action: str
) -> None:
    sut = MFKZQ01LMLightController(**{})
    action = sut.get_zha_action(data)
    assert action == expected_action


@pytest.mark.parametrize(
    "data, expected_action",
    [
        ({"command": "click", "args": {"click_type": "single"}}, "single"),
        ({"command": "click", "args": {"click_type": "double"}}, "double"),
        ({"command": "click", "args": {"click_type": "triple"}}, "triple"),
        ({"command": "click", "args": {"click_type": "quadruple"}}, "quadruple"),
        ({"command": "click", "args": {"click_type": "furious"}}, "furious"),
        (
            {"command": "attribute_updated", "args": {"value": True}},
            "attribute_updated",
        ),
    ],
)
def test_zha_action_WXKG01LMLightController(
    data: EventData, expected_action: str
) -> None:
    sut = WXKG01LMLightController(**{})
    action = sut.get_zha_action(data)
    assert action == expected_action


@pytest.mark.parametrize(
    "data, expected_action",
    [
        ({"command": "single"}, "single"),
        ({"command": "double"}, "double"),
        ({"command": "hold"}, "hold"),
        ({"command": "release"}, "release"),
    ],
)
def test_zha_action_WXKG11LMRemoteLightController(
    data: EventData, expected_action: str
) -> None:
    sut = WXKG11LMRemoteLightController(**{})
    action = sut.get_zha_action(data)
    assert action == expected_action


@pytest.mark.parametrize(
    "data, expected_action",
    [
        ({"args": {"attribute_id": 32768, "value": 0}}, ""),
        ({"args": {"attribute_id": 32768, "value": 1}}, "single"),
        ({"args": {"attribute_id": 32768, "value": 2}}, "double"),
        ({"args": {"attribute_id": 32768, "value": 3}}, "triple"),
        ({"args": {"attribute_id": 32768, "value": 4}}, "quadruple"),
        ({"args": {"attribute_id": 0, "value": True}}, ""),
        ({"args": {"attribute_id": 0, "value": 1}}, ""),
        ({"args": {"value": 1}}, ""),
    ],
)
def test_zha_action_WXKG11LMSensorSwitchLightController(
    data: EventData, expected_action: str
) -> None:
    sut = WXKG11LMSensorSwitchLightController(**{})
    sut.integration = ZHAIntegration(sut, {})
    action = sut.get_zha_action(data)
    assert action == expected_action


@pytest.mark.parametrize(
    "attribute_id, value, expected_action",
    [
        (0, True, "single"),
        (0, 1, "single"),
        (0, False, ""),
        (32768, 2, "double"),
        (32768, 3, "triple"),
    ],
)
def test_wxkg11lm_zha_single_press_on_off(
    attribute_id: int, value: int, expected_action: str
) -> None:
    sut = WXKG11LMSensorSwitchLightController(**{})
    sut.integration = ZHAIntegration(sut, {"single_press_on_off": True})
    data = {
        "command": "attribute_updated",
        "args": {"attribute_id": attribute_id, "value": value},
    }
    assert sut.get_zha_action(data) == expected_action


def test_type_WXCJKG13LMMediaPlayerController() -> None:
    sut = WXCJKG13LMMediaPlayerController()

    assert isinstance(sut, MediaPlayerController)
