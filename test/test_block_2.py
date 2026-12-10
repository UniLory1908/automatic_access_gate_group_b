from automatic_access_gate import AutomaticAccessGate
from automatic_access_gate_error import AutomaticAccessGateError


gate = AutomaticAccessGate()

try:
    print(gate.gate_angle)          # 0.0
    print(gate.gate_open)           # False
    print(gate.servo_pwm.duty_cycle)  # 5.0 with the mock

    gate.set_gate_angle(90)
    print(gate.gate_angle)          # 90.0
    print(gate.gate_open)           # True
    print(gate.servo_pwm.duty_cycle)  # 7.5 with the mock

    gate.set_gate_angle(180.0)
    print(gate.gate_angle)          # 180.0
    print(gate.gate_open)           # True
    print(gate.servo_pwm.duty_cycle)  # 10.0 with the mock

    gate.set_gate_angle(0)
    print(gate.gate_angle)          # 0.0
    print(gate.gate_open)           # False
    print(gate.servo_pwm.duty_cycle)  # 5.0 with the mock

    invalid_values = [
        True,
        "90",
        None,
        -1,
        181,
        float("nan"),
        float("inf"),
    ]

    for value in invalid_values:
        try:
            gate.set_gate_angle(value)
        except AutomaticAccessGateError as error:
            print(f"Correctly rejected {value!r}: {error}")
finally:
    gate.cleanup()