"""Runs SmartLed on simulated pins, so no Raspberry Pi is needed."""

from smart_led.fake_clock import FakeClock
from gpiozero import Device
from gpiozero.pins.mock import MockFactory

from smart_led.device import SmartLed

class Simulator:
    """Acts as the user: presses the button and looks at the LED."""

    def __init__(self, led_pin, button_pin):
        """Create simulated pins and a SmartLed that uses them."""
        # Must come before SmartLed, or gpiozero looks for real pins.
        Device.pin_factory = MockFactory()
        self._clock = FakeClock()
        self.smart_led = SmartLed(led_pin, button_pin, clock=self._clock.now)
        self._led_pin = Device.pin_factory.pin(led_pin)
        self._button_pin = Device.pin_factory.pin(button_pin)

    @property
    def led_is_on(self):
        """Return True if the LED pin is on at this moment."""
        return self._led_pin.state

    def press(self):
        """Press and release the button once."""
        self._button_pin.drive_low()    # pressed: the pin is connected to ground
        self._button_pin.drive_high()   # released
        # Wait long enough, so the next press is not taken for a bounce.
        self._clock.advance(1.0)
    