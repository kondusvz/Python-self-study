
natural_angular_freq = 1 / np.sqrt(inductance * capacitance)

resistance = np.array([resistance_a])
damping_ratio_a = (resistance[0] / 2) * np.sqrt(capacitance / inductance)
# damping_ratio_b = (resistance[1] / 2) * np.sqrt(capacitance / inductance)
# damping_ratio_c = (resistance[2] / 2) * np.sqrt(capacitance / inductance)

# ODE attempt

capacitor_voltages, inductor_currents = cc.calculate_R