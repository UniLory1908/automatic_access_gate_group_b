from automatic_access_gate import AutomaticAccessGate, GPIO


gate = AutomaticAccessGate()

try:
    GPIO._pin_states[gate.PIR_PIN] = GPIO.LOW
    print(gate.is_person_detected())  # Expected: False

    GPIO._pin_states[gate.PIR_PIN] = GPIO.HIGH
    print(gate.is_person_detected())  # Expected: True

    GPIO._pin_states[gate.PIR_PIN] = 5

    try:
        gate.is_person_detected()
    except Exception as error:
        print(type(error).__name__, error)
        # Expected:
        # AutomaticAccessGateError Invalid PIR sensor reading: 5
finally:
    gate.cleanup()