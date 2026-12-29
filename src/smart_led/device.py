"""Connects the mode logic to a real or simulated LED and button."""

import time
from gpiozero import Button, LED
from smart_led.controller import Mode, LedController

class SmartLed:
    """An LED whose mode changes each time the button is pressed."""

    def __init__(self, led_pin, button_pin, clock=time.monotonic):
        """Set up the LED and button on the given GPIO pin numbers."""
        self._controller = LedController(clock=clock)
        self._led = LED(led_pin)
        self._button = Button(button_pin)
        # No () here: gpiozero calls _on_press later, on every press.
        self._button.when_pressed = self._on_press

    @property
    def mode(self):
        """Return the current mode, as stored in the controller."""
        return self._controller.mode

    def _on_press(self):
        """Switch to the next mode and update the LED to match it."""
        self._controller.handle_press()
        if self.mode is Mode.OFF:
            self._led.off()
        elif self.mode is Mode.ON:
            self._led.on()
        else:
            self._led.blink()