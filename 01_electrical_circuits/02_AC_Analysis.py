import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import matplotlib.pyplot as plt
import numpy as np
import circuit_calculation as cc

# Parameters
rms_voltage = 5 # volts
resistance = 100 # ohms
inductance = 10e-3 # millihenries
capacitance = 1e-6 # microfarads
freq_range = np.logspace(1,5,500)

angular_frequency = 2 * np.pi * freq_range

L_reactance = angular_frequency * inductance
L_impedance = (L_reactance)*1j
C_reactance = 1 / (angular_frequency * capacitance)
C_impedance = -1j * (C_reactance)
total_reactance = L_reactance - C_reactance 

impedance = np.sqrt(np.pow(resistance,2) + np.pow((L_reactance - C_reactance), 2))

rms_current = rms_voltage / abs(impedance)
power_factor = resistance/abs(impedance)

real_power = rms_voltage * rms_current * power_factor

phase_angle = np.arctan((total_reactance) / resistance)

z_total = resistance + 1j * (angular_frequency * inductance - (1/(angular_frequency * capacitance)))

# Plot results
# plt.semilogx(freq_range, C_reactance)
# plt.semilogx(freq_range, L_reactance)
# plt.semilogx(freq_range, abs(impedance))
# fig1 = plt.figure()
# plt.semilogx(freq_range, impedance)
# fig2 = plt.figure()
# plt.semilogx(freq_range, rms_current)
# fig1.show()
# fig2.show()
# input()