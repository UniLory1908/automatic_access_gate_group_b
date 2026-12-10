try:
    import RPi.GPIO as GPIO
except (ImportError, RuntimeError):
    from mock import GPIO
from automatic_access_gate_error import AutomaticAccessGateError


class AutomaticAccessGate:

    PIR_PIN = 13

    def __init__(self):
        GPIO.setmode(GPIO.BOARD)
        GPIO.setup(self.PIR_PIN, GPIO.IN)

    def is_person_detected(self) -> bool:
        sensor_value = GPIO.input(self.PIR_PIN)

        if sensor_value not in (GPIO.HIGH, GPIO.LOW):
            raise AutomaticAccessGateError(
                f"Invalid PIR sensor reading: {sensor_value}"
            )

        return sensor_value == GPIO.HIGH

    def set_gate_angle(self, angle: float) -> None:
        pass

    def update_gate(self) -> None:
        pass

    def close_gate_override(self) -> None:
        pass

    def cleanup(self) -> None:
        GPIO.cleanup()
