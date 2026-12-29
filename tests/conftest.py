import pytest

from smart_led.simulator import Simulator


@pytest.fixture
def simulator():
    return Simulator(led_pin=17, button_pin=2)