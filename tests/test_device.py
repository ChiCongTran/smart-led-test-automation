"""Tests for button, logic and LED working together on simulated pins."""

from smart_led.controller import Mode

def test_device_starts_with_led_off(simulator):
    """Before any press, the mode is OFF and the LED is dark."""   
    assert simulator.smart_led.mode is Mode.OFF
    assert simulator.led_is_on is False

def test_first_press_turns_led_on(simulator):
    """One press switches the LED on."""
    simulator.press()

    assert simulator.smart_led.mode is Mode.ON
    assert simulator.led_is_on is True

def test_second_press_starts_blinking(simulator):
    """Two presses start BLINK mode."""
    simulator.press()
    simulator.press()

    # Do not check led_is_on: a blinking LED is sometimes on, sometimes off.
    assert simulator.smart_led.mode is Mode.BLINK

def test_third_press_turns_led_off(simulator):
    """Three presses complete the cycle and switch the LED off."""
    simulator.press()
    simulator.press()
    simulator.press()
    assert simulator.smart_led.mode is Mode.OFF
    assert simulator.led_is_on is False