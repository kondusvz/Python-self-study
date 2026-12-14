import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import matplotlib.pyplot as plt
import numpy as np
import circuit_calculation as cc

def generate_report(resistors, fixed_voltages):
    node_voltages = cc.solve_dc_circuit(resistors, fixed_voltages)

    print("Node voltages:")
    for node, voltage in sorted(node_voltages.items()):
        print(f"  Node {node}: {voltage:.3f} V")

    print("\nResistor results:")

    total_power = 0

    for name, node_a, node_b, resistance in resistors:
        voltage_drop = node_voltages[node_a] - node_voltages[node_b]
        current = voltage_drop / resistance
        power = current**2 * resistance

        total_power += power

        print(
            f"  {name}: "
            f"Current = {current * 1000:.3f} mA, "
            f"Power = {power * 1000:.3f} mW"
        )

    print(f"\nTotal resistor power: {total_power * 1000:.3f} mW")
    
    return 



# Circuit A — configuration
fixed_voltages_A = {
    0: 0.0,    # Ground
    1: 12.0    # Positive terminal of DC supply
}

resistors_A = [
    ("R1", 1, 2, 1000),
    ("R2", 2, 0, 2000),
]

fixed_voltages_B = {
    0: 0.0,    # Ground
    1: 10.0    # Positive terminal of DC supply
}

resistors_B = [
    ("R1", 1, 2, 1000),
    ("R2", 2, 3, 2000),
    ("R3", 2, 0, 3000),
    ("R4", 3, 0, 4000)
]

fixed_voltages_C = {
    0: 0.0,    # Ground
    1: 10.0,    # Positive terminal of V1 supply
    3: 5.0     # Positive terminal of V2 supply
    
}

resistors_C = [
    ("R1", 1, 2, 1000),
    ("R2", 2, 3, 2000),
    ("R3", 2, 0, 1000)
]
# print("_" * 30)
# print("Report A\n")
# generate_report(resistors_A,fixed_voltages_A)
# print("_" * 30)
# print("Report B\n")
# generate_report(resistors_B, fixed_voltages_B)
# print("_" * 30)
# print("Report C\n")
# generate_report(resistors_C, fixed_voltages_C)

v_for_kcl = cc.solve_dc_circuit(resistors_A,fixed_voltages_A)

print(v_for_kcl)
pd1 = v_for_kcl[resistors_A[0][1]] - v_for_kcl[resistors_A[0][2]]
pd2 = v_for_kcl[resistors_A[1][1]] - v_for_kcl[resistors_A[1][2]]
cur1 = pd1/resistors_A[0][3]
cur2 = pd2/resistors_A[1][3]
curt = 12/3000
print(curt - (cur1 + cur2))
    



