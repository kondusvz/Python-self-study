"""Assignment 01–04: RC transient analysis and charging-curve plot."""

import numpy as np
import matplotlib.pyplot as plt
import circuit_calculation as cc

# %% Circuit Parameters
resistance = 1000
capacitance = 1e-6
v_in = 5
measurement_time = 1
percentage = 90

t_const = cc.calculate_time_constant(resistance, capacitance)
simulation_duration = 5 * t_const
resolution = 1000

# %% Individual Circuit Calculations
v_cap = cc.calculate_capacitor_voltage(v_in, measurement_time, t_const)
f_cutoff = cc.calculate_cutoff_frequency(t_const)
charge_time = cc.calculate_charge_time(t_const, percentage)

print(f"Time constant: {t_const:.3g} s")
print(f"Capacitor voltage at {measurement_time:.3g} s: {v_cap:.3g} V")
print(f"Cutoff frequency: {f_cutoff:.3g} Hz")
print(f"Charges to {percentage}% in {charge_time:.3g} s")

# %% Generate and Plot Charging Curve
time_values = np.linspace(0, simulation_duration, resolution)
cap_voltages = cc.calculate_capacitor_voltage(v_in, time_values, t_const)

plt.figure(figsize=(10, 6))
plt.plot(time_values, cap_voltages, label="Capacitor voltage")
plt.axvline(x=t_const, linestyle="--", linewidth=1, label="Time constant")
plt.axhline(
    y=cc.calculate_capacitor_voltage(v_in, t_const, t_const),
    linestyle="--",
    linewidth=1,
    label="63.2% of supply voltage",
)
plt.title("Capacitor Charging Curve")
plt.xlabel("Time (s)")
plt.ylabel("Capacitor voltage (V)")
plt.grid(linewidth=0.2)
plt.legend()
plt.tight_layout()
plt.show()
