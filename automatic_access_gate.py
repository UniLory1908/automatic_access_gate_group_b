try:
    import RPi.GPIO as GPIO
except (ImportError, RuntimeError):
    from mock import GPIO
from automatic_access_gate_error import AutomaticAccessGateError

class AutomaticAccessGate:

    PIR_PIN = 13
    SERVO_PIN = 12
    BUTTON_PIN = 16

    def __init__(self):
        GPIO.setmode(GPIO.BOARD)
        GPIO.setup(self.PIR_PIN, GPIO.IN)

        GPIO.setup(self.SERVO_PIN, GPIO.OUT)

        GPIO.setup(
            self.BUTTON_PIN,
            GPIO.IN,
            pull_up_down=GPIO.PUD_DOWN
        )

        self.servo_pwm = GPIO.PWM(self.SERVO_PIN, 50)
        self.servo_pwm.start(5.0)

        self.gate_angle = 0.0
        self.gate_open = False

    def is_person_detected(self) -> bool:
        sensor_value = GPIO.input(self.PIR_PIN)

        if sensor_value not in (GPIO.HIGH, GPIO.LOW):
            raise AutomaticAccessGateError(
                f"Invalid PIR sensor reading: {sensor_value}"
            )

        return sensor_value == GPIO.HIGH

    def set_gate_angle(self, angle: float) -> None:
        if (
                isinstance(angle, bool)
                or not isinstance(angle, (int, float))
                or angle < 0
                or angle > 180
        ):
            raise AutomaticAccessGateError(
                "Gate angle must be a number between 0 and 180 degrees"
            )

        angle = float(angle)
        duty_cycle = 5.0 + angle / 36.0

        self.servo_pwm.ChangeDutyCycle(duty_cycle)

        self.gate_angle = angle
        self.gate_open = angle > 0.0

    def update_gate(self) -> None:
        if self.is_person_detected():
            if not self.gate_open:
                self.set_gate_angle(90.0)
        else:
            if self.gate_open:
                self.set_gate_angle(0.0)

    def close_gate_override(self) -> None:
        if GPIO.input(self.BUTTON_PIN) == GPIO.HIGH:
            self.set_gate_angle(0.0)

    def cleanup(self) -> None:
        self.servo_pwm.stop()
        GPIO.cleanup()