from enum import Enum

class Mode(Enum):
    OFF = "off"
    ON = "on"
    BLINK = "blink"

class LedController:
    def __init__(self):
        self._mode = Mode.OFF

    @property
    def mode(self):
        return self._mode
    
    def handle_press(self):
        if self._mode is Mode.OFF:
            self._mode = Mode.ON
        elif self._mode is Mode.ON:
            self._mode = Mode.BLINK
        else:
            self._mode = Mode.OFF