"""LED mode logic. Pure Python: no hardware and no gpiozero needed."""

from enum import Enum

class Mode(Enum):
    """The three modes the LED can be in."""

    OFF = "off"
    ON = "on"
    BLINK = "blink"

class LedController:
    """Remembers the current mode and decides which mode comes next."""
    def __init__(self):
        """Start in OFF mode."""
        self._mode = Mode.OFF

    @property
    def mode(self):
        """Return the current mode (read-only)."""
        return self._mode
    
    def handle_press(self):
        """Move one step in the cycle: OFF -> ON -> BLINK -> OFF."""
        if self._mode is Mode.OFF:
            self._mode = Mode.ON
        elif self._mode is Mode.ON:
            self._mode = Mode.BLINK
        else:
            self._mode = Mode.OFF