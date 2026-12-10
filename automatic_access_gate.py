try:
    import RPi.GPIO as GPIO
except (ImportError, RuntimeError):
    from mock import GPIO
from automatic_access_gate_error import AutomaticAccessGateError


class AutomaticAccessGate:

    PIN_PIR = 12

    def __init__(self):
        GPIO.setmode(GPIO.BOARD)
        GPIO.setup(self.PIN_PIR, GPIO.IN)

    def is_person_detected(self) -> bool:
        value = GPIO.input(self.PIN_PIR)
        if value == GPIO.HIGH:
            return True
        elif value == GPIO.LOW:
            return False
        else:
            raise AutomaticAccessGateError

    def set_gate_angle(self, angle: float) -> None:
        pass

    def update_gate(self) -> None:
        pass

    def close_gate_override(self) -> None:
        pass

    def cleanup(self) -> None:
        GPIO.cleanup()
