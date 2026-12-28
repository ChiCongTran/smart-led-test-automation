from gpiozero import Button, LED
from smart_led.controller import Mode, LedController

class SmartLed:
    def __init__(self, led_pin, button_pin):
        self._controller = LedController()
        self._led = LED(led_pin)
        self._button = Button(button_pin)
        self._button.when_pressed = self._on_press

    @property
    def mode(self):
        return self._controller.mode

    def _on_press(self):
        self._controller.handle_press()
        if self.mode is Mode.OFF:
            self._led.off()
        elif self.mode is Mode.ON:
            self._led.on()
        else:
            self._led.blink()