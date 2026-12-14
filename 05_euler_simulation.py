"""Assignment 05: compare forward Euler RC simulation with the analytical solution."""

import numpy as np
import matplotlib.pyplot as plt
import circuit_calculation as cc

# %% Circuit Parameters
resistance = 1000
capacitance = 1e-6
v_in = 5

t_const = cc.calculate_time_constant(resistance, capacitance)
simulation_duration = 5 * t_const
resolutions = [10, 50, 100, 1000]

# %% Numerical Simulation and Error Analysis
simulation_results = {}

for resolution in resolutions:
    time_values = np.linspace(0, simulation_duration, resolution)
    analytical_voltages = cc.calculate_capacitor_voltage(v_in, time_values, t_const)
    euler_voltages = cc.fwd_eulers_approx(
        v_in, simulation_duration, t_const, resolution
    )
    max_error = cc.max_absolute_error(euler_voltages, analytical_voltages)

    simulation_results[resolution] = {
        "time": time_values,
        "analytical": analytical_voltages,
        "euler": euler_voltages,
        "max_error": max_error,
    }

    print(
        f"Resolution: {resolution:4d} | "
        f"Maximum absolute error: {max_error:.5g} V"
    )

# %% Plot Results
plt.figure(figsize=(10, 6))
reference = simulation_results[1000]
plt.plot(
    reference["time"],
    reference["analytical"],
    label="Analytical solution",
    color="black",
    linewidth=2,
)

for resolution in resolutions:
    result = simulation_results[resolution]
    plt.plot(
        result["time"],
        result["euler"],
        label=f"Forward Euler ({resolution} points)",
        linestyle="--",
        linewidth=1,
    )

plt.axvline(x=t_const, linestyle=":", linewidth=1, label="Time constant")
plt.axhline(
    y=cc.calculate_capacitor_voltage(v_in, t_const, t_const),
    linestyle=":",
    linewidth=1,
    label="63.2% of supply voltage",
)
plt.title("RC Circuit: Analytical vs Forward Euler")
plt.xlabel("Time (s)")
plt.ylabel("Capacitor voltage (V)")
plt.grid(linewidth=0.2)
plt.legend()
plt.tight_layout()
plt.show()
