from smart_led.controller import LedController, Mode

def test_controller_starts_off():
    controller = LedController()
    assert controller.mode is Mode.OFF

def test_first_press_turns_led_on():
    controller = LedController()
    controller.handle_press()
    assert controller.mode is Mode.ON

def test_second_press_turns_blink():
    controller = LedController()
    controller.handle_press()
    controller.handle_press()
    assert controller.mode is Mode.BLINK

def test_third_press_turns_off():
    controller = LedController()
    controller.handle_press()
    controller.handle_press()
    controller.handle_press()
    assert controller.mode is Mode.OFF
    