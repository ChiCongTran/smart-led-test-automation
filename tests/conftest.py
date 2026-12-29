"""Shared pytest fixtures. pytest loads this file automatically."""

import pytest

from smart_led.simulator import Simulator


@pytest.fixture
def simulator():
    """Give each test its own new simulator, starting in OFF mode."""
    return Simulator(led_pin=17, button_pin=2)