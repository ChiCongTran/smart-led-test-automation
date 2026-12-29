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

# Each row is one test: (seconds between two presses, mode expected afterwards).
@pytest.mark.parametrize(
    "gap, expected_mode",
    [
        (0.049, Mode.ON),  # just below the limit
        (0.05, Mode.BLINK),  # exactly at the limit
        (0.051, Mode.BLINK),  # just above the limit
    ],
)
def test_second_press_near_debounce_limit(gap, expected_mode):
    """A second press counts only if at least 0.05 s have passed."""
    clock = FakeClock()
    controller = LedController(debounce_seconds=0.05, clock=clock.now)

    controller.handle_press()
    clock.advance(gap)
    controller.handle_press()

    assert controller.mode is expected_mode
    