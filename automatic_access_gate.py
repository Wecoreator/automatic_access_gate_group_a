try:
    import RPi.GPIO as GPIO
except (ImportError, RuntimeError):
    from mock import GPIO
from automatic_access_gate_error import AutomaticAccessGateError


class AutomaticAccessGate:

    PIN_PIR = 29
    PIN_SERVO = 12
    PIN_BTN = 36
    gate_angle = 0.0
    gate_open = False

    def __init__(self):
        GPIO.setmode(GPIO.BOARD)
        GPIO.setup(self.PIN_PIR, GPIO.IN)
        GPIO.setup(self.PIN_SERVO, GPIO.OUT)
        GPIO.setup(self.PIN_BTN, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
        self.servo = GPIO.PWM(self.PIN_SERVO, 50)
        self.servo.start(0.0)


    def is_person_detected(self) -> bool:
        value = GPIO.input(self.PIN_PIR)
        if value == GPIO.HIGH:
            return True
        elif value == GPIO.LOW:
            return False
        else:
            raise AutomaticAccessGateError

    def set_gate_angle(self, angle: float) -> None:
        if isinstance(angle, (int, float)) and not isinstance(angle, bool):
            if not 0.0 <= angle <= 180.0:
                raise AutomaticAccessGateError

            duty_cycle = 5 + (angle / 180.0) * 5
            self.servo.ChangeDutyCycle(duty_cycle)
            self.gate_angle = angle

            if angle > 0.0:
                self.gate_open = True
            else:
                self.gate_open = False

        else:
            raise AutomaticAccessGateError

    def update_gate(self) -> None:
        if self.is_person_detected():
            self.set_gate_angle(90.0)
        else:
            self.set_gate_angle(0.0)

    def close_gate_override(self) -> None:
        print("Button:", GPIO.input(self.PIN_BTN))

        value = GPIO.input(self.PIN_BTN)
        if value == GPIO.HIGH:
            self.set_gate_angle(0.0)

    def cleanup(self) -> None:
        self.servo.stop()
        GPIO.cleanup()
