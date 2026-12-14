"""
Series RLC Circuit — Transient Response and Numerical Analysis

A series RLC circuit was simulated using the Forward Euler numerical integration method to investigate the effects of resistance on transient behaviour. Three 
resistance values (10 Ω, 63.25 Ω and 150 Ω) were evaluated with constant inductance (10 mH), capacitance (10 µF) and a 5 V DC step input.

The 10 Ω circuit exhibited an underdamped response, with oscillations and voltage overshoot caused by energy exchange between the capacitor and inductor. Increasing 
resistance to approximately 63.25 Ω produced critical damping, allowing the capacitor voltage to approach steady state without oscillation. At 150 Ω, the circuit 
became overdamped, resulting in a slower, non-oscillatory response.

Numerical convergence was investigated by varying the simulation resolution from 100 to 10,000 points. At low resolutions, Forward Euler produced significant 
numerical instability, including physically unrealistic voltage magnitudes. Increasing the resolution reduced these errors, with the underdamped peak voltage 
approaching approximately 8.02 V.

Overall, the simulation reproduced the theoretically expected damping characteristics and demonstrated the importance of selecting an appropriate integration 
time step to obtain reliable numerical results.

"""





import circuit_calculation as cc
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter
from tabulate import tabulate



# Test parameters

inductance = 10e-3
capacitance = 10e-6
supply_voltage = 5
simulation_duration = 20e-3
resistance_a = 10
resistance_b = 63.25
resistance_c = 150
resolution = 10000

# Initial conditions

# Constants 
natural_angular_freq = 1 / np.sqrt(inductance * capacitance)

resistance = np.array([resistance_a, resistance_b, resistance_c])
damping_ratio_a = (resistance[0] / 2) * np.sqrt(capacitance / inductance)
damping_ratio_b = (resistance[1] / 2) * np.sqrt(capacitance / inductance)
damping_ratio_c = (resistance[2] / 2) * np.sqrt(capacitance / inductance)

# plotting

capacitor_voltages, inductor_currents = cc.calculate_RLC_response(resolution,simulation_duration,supply_voltage,resistance,capacitance,inductance)
       
time_values = np.linspace(0,simulation_duration,resolution)   


fig, ((ax1, ax2, ax3),( ax4, ax5, ax6)) = plt.subplots(
    
    2, 3, layout="constrained", figsize=(18,10)
)   

for ax in fig.axes:
    ax.xaxis.set_major_formatter(FormatStrFormatter("%.3g"))
    ax.grid(axis='y', linewidth='0.5')
    ax.set_xlabel("Time (ms)")
    

ax1.plot(time_values * 1000, capacitor_voltages[0])
ax1.set_title(f"Capacitor Voltage | {resistance[0]:.4g}Ω resistor")
ax1.set_ylabel("Voltage (V)", fontsize=14)


ax2.plot(time_values * 1000,capacitor_voltages[1])
ax2.set_title(f"Capacitor Voltage | {resistance[1]:.4g}Ω resistor")


ax3.plot(time_values * 1000,capacitor_voltages[2])
ax3.set_title(f"Capacitor Voltage | {resistance[2]:.4g}Ω resistor")


ax4.plot(time_values * 1000,inductor_currents[0])
ax4.set_title(f"Inductor current | {resistance[0]:.4g}Ω resistor")
ax4.set_ylabel("Current (A)", fontsize=14)


ax5.plot(time_values * 1000,inductor_currents[1])
ax5.set_title(f"Inductor current | {resistance[1]:.4g}Ω resistor")


ax6.plot(time_values * 1000,inductor_currents[2])
ax6.set_title(f"Inductor current | {resistance[2]:.4g}Ω resistor")



plt.show()

o_shoot_a = cc.calculate_overshoot(max(capacitor_voltages[0]),supply_voltage,0) * 100
o_shoot_b = cc.calculate_overshoot(max(capacitor_voltages[1]),supply_voltage,0) * 100
o_shoot_c = cc.calculate_overshoot(max(capacitor_voltages[2]),supply_voltage,0) * 100
pk_timea = time_values[np.argmax(capacitor_voltages[0])] * 1000
pk_timeb = time_values[np.argmax(capacitor_voltages[1])] * 1000
pk_timec = time_values[np.argmax(capacitor_voltages[2])] * 1000


print(f"\nNatural angular frequency: {natural_angular_freq:.5g} rad/s\n")
print(tabulate([[f"Resolution: {resolution}",f"{resistance[0]:.3g}Ω resistor", f"{resistance[1]:.3g}Ω resistor", f"{resistance[2]:.3g}Ω resistor"],
                ["Max Capacitor voltage (V)", round(max(capacitor_voltages[0]), 3), round(max(capacitor_voltages[1]),3) , round(max(capacitor_voltages[2]), 3)],
                ["Peak time (ms)", pk_timea, pk_timeb, pk_timec ],
                ["Damping ratio", round(damping_ratio_a, 3), round(damping_ratio_b, 3), round(damping_ratio_c, 3)],
                ["Overshoot (%)", round(o_shoot_a,2), o_shoot_b, o_shoot_c],
                ["Final voltage (V)", round(capacitor_voltages[0,-1],3), round(capacitor_voltages[1,-1],3), round(capacitor_voltages[2,-1],3)],
                ["Final current (A)", round(inductor_currents[0,-1],5), round(inductor_currents[1,-1],5), round(inductor_currents[2,-1],5)]
                
                
                ]
               , headers="firstrow"))


