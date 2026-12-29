"""LED mode logic. Pure Python: no hardware and no gpiozero needed."""

import time
from enum import Enum

class Mode(Enum):
    """The three modes the LED can be in."""

    OFF = "off"
    ON = "on"
    BLINK = "blink"

class LedController:
    """Remembers the current mode and decides which mode comes next."""
    def __init__(self, debounce_seconds=0.05, clock=time.monotonic): # It is a stopwatch that only counts forward and remains unaffected when the main time is adjusted.
        """Start in OFF mode, with no press seen yet."""
        self._mode = Mode.OFF
        self._debounce_seconds = debounce_seconds
        # No () here: we store the function and call it on every press.
        self._clock = clock
        self._last_press_time = None # never press, so the first time is always counted.

    @property
    def mode(self):
        """Return the current mode (read-only)."""
        return self._mode
    
    def handle_press(self):
        """Move one step in the cycle, unless the press is just bouncing"""
        now = self._clock()
        if self._last_press_time is not None:
            # Too soon after the last press: the button is bouncing.
            if now - self._last_press_time < self._debounce_seconds:
                return # The `return` statement exits the function immediately, so the mode remains unchanged.
        self._last_press_time = now

        if self._mode is Mode.OFF:
            self._mode = Mode.ON
        elif self._mode is Mode.ON:
            self._mode = Mode.BLINK
        else:
            self._mode = Mode.OFF