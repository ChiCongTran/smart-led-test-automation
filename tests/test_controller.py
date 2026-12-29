"""Tests for the mode logic only: no pins, no gpiozero."""

import pytest
from smart_led.controller import LedController, Mode
from smart_led.fake_clock import FakeClock

# Each row is one test: (number of presses, mode expected afterwards).
@pytest.mark.parametrize(
    "presses, expected_mode",
    [
        (0, Mode.OFF),
        (1, Mode.ON),
        (2, Mode.BLINK),
        (3, Mode.OFF),
        (4, Mode.ON),
        (6, Mode.OFF),
    ],
)
def test_mode_after_presses(presses, expected_mode):
    """The mode follows OFF -> ON -> BLINK -> OFF, one step per press."""
    clock = FakeClock()
    controller = LedController(clock=clock.now)

    for _ in range(presses):
        controller.handle_press()
        # Wait long enough, so the next press is not taken for a bounce.
        clock.advance(1.0)  

    assert controller.mode is expected_mode

    