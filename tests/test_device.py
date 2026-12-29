from smart_led.controller import Mode

def test_device_starts_with_led_off(simulator):   
    assert simulator.smart_led.mode is Mode.OFF
    assert simulator.led_is_on is False

def test_first_press_turns_led_on(simulator):
    simulator.press()

    assert simulator.smart_led.mode is Mode.ON
    assert simulator.led_is_on is True

def test_second_press_starts_blinking(simulator):
    simulator.press()
    simulator.press()
    assert simulator.smart_led.mode is Mode.BLINK
    assert simulator.led_is_on is True

def test_third_press_turns_led_off(simulator):
    simulator.press()
    simulator.press()
    simulator.press()
    assert simulator.smart_led.mode is Mode.OFF
    assert simulator.led_is_on is False