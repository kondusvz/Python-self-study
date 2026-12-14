"""Assignment 06: Bode plots and cutoff-frequency verification for RC filters."""

import numpy as np
import matplotlib.pyplot as plt
import circuit_calculation as cc

# %% Circuit Parameters
resistance = 1000
capacitance = 1e-6
max_exponent = 5
resolution = 1000

t_const = cc.calculate_time_constant(resistance, capacitance)
f_cutoff = cc.calculate_cutoff_frequency(t_const)
frequencies = np.logspace(0, max_exponent, resolution)

print(f"Cutoff frequency: {f_cutoff:.3g} Hz")

# %% Frequency Response
lp_transfer = cc.low_pass_filter(t_const, max_exponent, resolution)
hp_transfer = cc.high_pass_filter(t_const, max_exponent, resolution)

lp_magnitude = cc.calculate_magnitude(lp_transfer)
hp_magnitude = cc.calculate_magnitude(hp_transfer)
lp_phase = cc.calculate_phase(lp_transfer)
hp_phase = cc.calculate_phase(hp_transfer)

# %% Plot Bode Responses
fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(
    2, 2, layout="constrained", figsize=(10, 7)
)

for ax in (ax1, ax2, ax3, ax4):
    ax.axvline(x=f_cutoff, linestyle="dashed")

ax1.semilogx(frequencies, lp_magnitude)
ax1.set_title("Low pass magnitude")
ax1.set_ylabel("Gain magnitude (dB)")
ax1.set_xlabel("Frequency (Hz)")

ax2.semilogx(frequencies, hp_magnitude)
ax2.set_title("High pass magnitude")
ax2.set_ylabel("Gain magnitude (dB)")
ax2.set_xlabel("Frequency (Hz)")

ax3.semilogx(frequencies, lp_phase)
ax3.set_title("Low pass phase")
ax3.set_ylabel("Phase difference (°)")
ax3.set_xlabel("Frequency (Hz)")

ax4.semilogx(frequencies, hp_phase)
ax4.set_title("High pass phase")
ax4.set_ylabel("Phase difference (°)")
ax4.set_xlabel("Frequency (Hz)")

plt.show()

# %% Verification at Cutoff Frequency
lp_at_cutoff = cc.low_pass_filter(t_const, is_sweep=False, frequency=f_cutoff)
hp_at_cutoff = cc.high_pass_filter(t_const, is_sweep=False, frequency=f_cutoff)

print(f"Low-pass Voltage gain magnitude: {abs(lp_at_cutoff):.5g}")
print(f"Low-pass Voltage gain in dB: {cc.calculate_magnitude(lp_at_cutoff):.5g} dB")
print(f"Low-pass phase at cutoff: {cc.calculate_phase(lp_at_cutoff):.5g}°")

print(f"High-pass Voltage gain magnitude: {abs(hp_at_cutoff):.5g}")
print(f"High-pass Voltage gain in dB: {cc.calculate_magnitude(hp_at_cutoff):.5g} dB")
print(f"High-pass phase at cutoff: {cc.calculate_phase(hp_at_cutoff):.5g}°")
