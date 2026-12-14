import numpy as np
import matplotlib.pyplot as plt

def calculate_time_constant(resistance, capacitance):
    """
    Calculate the time constant of an RC circuit
    
    Formula: 
        Tc = R * C 

    Args: 
        resistance: Resistance in Ohms
        capacitance: Capacitance in Farads

    Returns: 
        Time constant in seconds.
    """

    return resistance * capacitance


def calculate_capacitor_voltage(v_in, time, time_constant):
    """
    Calculate the capacitor voltage analytically.
    
    Formula: 
        Vc = V_in * (1 - exp(-time / time_constant))

    Args: 
        v_in: Supply voltage in volts.
        time: Time in seconds. Can be a single value or a NumPy array.
        time_constant: Time constant in seconds 

    Returns: 
        Capacitor voltage in volts.
    """
    return v_in * (1 - np.exp(-time / time_constant))


def calculate_cutoff_frequency(time_constant):
    """
    Calculate cutoff frequency. Frequency at which the output signal's power drops to 50% of the passband value.

    Formula: 
        1 / (2 * pi * time_constant) 

    Args: 
        time_constant: Time constant in seconds, can be a single value or NumPy array. 

    Returns: 
        Cutoff frequency in Hz.
    """
    return 1 / (2 * np.pi * time_constant)


def calculate_charge_time(time_constant, percentage):
    """
    Calculate the time taken for the capacitor to charge to a given percentage. Assumes the capacitor starts uncharged.

    Formula: 
        - time_constant * log(1 - (required_percentage / 100))

    Args: 
        time_constant: Time constant in seconds, can be a single value or NumPy array.
        percentage: Required capacitor charge percentage.
    
    Returns: 
        Time taken in seconds.
    """
    ratio = percentage / 100
    return -time_constant * np.log(1 - ratio)


def fwd_eulers_approx(v_in, simulation_duration, t_constant, resolution):
    """
    Calculate the capacitor voltage numerically, using the forward Euler's method. 

    Formula: 
        Vcₙ₊₁ = Vcₙ + Δt • ((Vin - Vcₙ) / τ)
    
    Args: 
        v_in: Supply Voltage in volts.
        simulation_duration: Total time period in seconds. 
        t_constant: Time constant in seconds. Single value. 
        resolution: Required amount of plot points. Integer value of at least 2.

    Returns: 
        NumPy array of numerically calculated capacitor voltage values in volts.
    """
    v_cap = [0]
    interval = simulation_duration / (resolution - 1)

    for x in range(resolution - 1):
        v_cap.append(
            v_cap[x] + interval * ((v_in - v_cap[x]) / t_constant)
        )

    return np.array(v_cap)


def max_absolute_error(cap_euler, cap_analytical):
    """
    Calculate the absolute error between the analytical and numerical capacitor voltage solutions.

    Formula: 
        Error = |numerical - analytical|
    
    Args: 
        cap_euler: Numerical capacitor voltage values in volts, single value or NumPy array.
        cap_analytical: Analytical capacitor voltage values in volts, single value or NumPy array.

    Returns: 
        Maximum absolute voltage error in volts.
    """
    return np.max(np.abs(cap_euler - cap_analytical))


def low_pass_filter(time_constant, max_exponent = 0, resolution = 0, is_sweep = True, frequency = 0):
    """Calculate the complex transfer function of a first-order RC low-pass filter. 
    
    Frequency range:
    10^0 to 10^max_exponent Hz (1 Hz to 10^max_exponent Hz).
    Frequencies are logarithmically spaced.

    Formula:
        H(jω) = 1 / (1 + jωRC)

    Args:
        time_constant: RC time constant in seconds. 
        max_exponent: Base-10 exponent defining the upper frequency limit. Default = 0.
        resolution: Amount of frequencies. Default = 0.
        frequency: Target frequency for arithmetic in Hz. Default = 0.
        is_sweep: Boolean value to determine array or scalar return. Default = 1 

    Returns:
        Complex voltage transfer function (dimensionless).
        Scalar or NumPy array, depending on is_sweep.
    """
    
    if is_sweep: 
            omega = 2 * np.pi * np.logspace(0,max_exponent, resolution)
    else: 
            omega = 2 * np.pi * frequency
    
    return 1 / (1 + 1j * omega * time_constant)



def high_pass_filter(time_constant, max_exponent = 0, resolution = 0, is_sweep = True, frequency = 0):
    """Calculate the complex transfer function of a first-order RC high-pass filter. 
    
    Frequency range:
    10^0 to 10^max_exponent Hz (1 Hz to 10^max_exponent Hz).
    Frequencies are logarithmically spaced.

    Formula:
        H(jω) = jwRC / (1 + jωRC)

    Args:
        time_constant: RC time constant in seconds. 
        max_exponent: Base-10 exponent defining the upper frequency limit. Default = 0.
        resolution: Amount of frequencies. Default = 0.
        frequency: Target frequency for arithmetic in Hz. Default = 0.
        is_sweep: Boolean value to determine array or scalar return. Default = True. 

    Returns:
        Complex voltage transfer function (dimensionless).
        Scalar or NumPy array, depending on is_sweep.
    """
    if is_sweep: 
        omega = 2 * np.pi * np.logspace(0,max_exponent, resolution)
    else:
        omega = 2 * np.pi * frequency
    
    return (1j * omega * time_constant) / ( 1 + 1j * omega * time_constant)


def calculate_magnitude(transfer_function):
    """Calculate the voltage gain magnitude in decibels from the complex transfer function."""
    return 20 * np.log10(np.abs(transfer_function))


def calculate_phase(transfer_function):
    return np.angle(transfer_function, 1)
 

# %% Circuit Parameters

resistance = 1000
capacitance = 1e-6
v_in = 5
measurement_time = 1
percentage = 90

t_const = calculate_time_constant(resistance, capacitance)
simulation_duration = 5 * t_const

resolutions = [10, 50, 100, 1000]


# %% Individual Circuit Calculations

v_cap = calculate_capacitor_voltage(
    v_in, measurement_time, t_const
)

f_cutoff = calculate_cutoff_frequency(t_const)
charge_time = calculate_charge_time(t_const, percentage)

# print(f"Time constant: {t_const:.3g} s")
# print(f"Capacitor voltage at {measurement_time:.3g} s: {v_cap:.3g} V")
print(f"Cutoff frequency: {f_cutoff:.3g} Hz")
# print(f"Charges to {percentage}% in {charge_time:.3g} s")


# %% Numerical Simulation and Error Analysis

# simulation_results = {}

# for resolution in resolutions:

#     time_values = np.linspace(
#         0, simulation_duration, resolution
#     )

#     analytical_voltages = calculate_capacitor_voltage(
#         v_in, time_values, t_const
#     )

#     euler_voltages = fwd_eulers_approx(
#         v_in, simulation_duration, t_const, resolution
#     )

#     max_error = max_absolute_error(
#         euler_voltages, analytical_voltages
#     )

#     simulation_results[resolution] = {
#         "time": time_values,
#         "analytical": analytical_voltages,
#         "euler": euler_voltages,
#         "max_error": max_error
#     }

#     print(
#         f"Resolution: {resolution:4d} | "
#         f"Maximum absolute error: {max_error:.5g} V"
#     )


# %% Plot Results

# plt.figure(figsize=(10, 6))

# reference = simulation_results[1000]

# plt.plot(
#     reference["time"],
#     reference["analytical"],
#     label="Analytical solution",
#     color="black",
#     linewidth=2
# )

# for resolution in resolutions:

#     result = simulation_results[resolution]

#     plt.plot(
#         result["time"],
#         result["euler"],
#         label=f"Forward Euler ({resolution} points)",
#         linestyle="--",
#         linewidth=1
#     )

# plt.axvline(
#     x=t_const,
#     linestyle=":",
#     linewidth=1,
#     label="Time constant"
# )

# plt.axhline(
#     y=calculate_capacitor_voltage(v_in, t_const, t_const),
#     linestyle=":",
#     linewidth=1,
#     label="63.2% of supply voltage"
# )

# plt.title("RC Circuit: Analytical vs Forward Euler")
# plt.xlabel("Time (s)")
# plt.ylabel("Capacitor voltage (V)")
# plt.grid(linewidth=0.2)
# plt.legend()
# plt.tight_layout()
# plt.show()


fig, ((ax1, ax2),(ax3, ax4)) = plt.subplots(
    2, 2, layout='constrained', figsize=(10, 7))

lp_magnitude = calculate_magnitude(low_pass_filter(t_const, 5, 1000))
hp_magnitude = calculate_magnitude(high_pass_filter(t_const, 5, 1000))
lp_phase = calculate_phase(low_pass_filter(t_const, 5, 1000))
hp_phase = calculate_phase(high_pass_filter(t_const, 5, 1000))

ax1.axvline(x=f_cutoff, linestyle ='dashed')
ax2.axvline(x=f_cutoff, linestyle ='dashed')
ax3.axvline(x=f_cutoff, linestyle ='dashed')
ax4.axvline(x=f_cutoff, linestyle ='dashed')

ax1.semilogx(np.logspace(0,5,1000), lp_magnitude)
ax1.set_title('Low pass magnitude')
ax1.set_ylabel("Gain magnitude (dB)")
ax1.set_xlabel("Frequency (Hz)")

ax2.semilogx(np.logspace(0,5,1000), hp_magnitude)
ax2.set_title('High pass magnitude')
ax2.set_ylabel("Gain magnitude (dB)")
ax2.set_xlabel("Frequency (Hz)")

ax3.semilogx(np.logspace(0,5,1000), lp_phase)
ax3.set_title('Low pass phase')
ax3.set_ylabel("Phase difference (\u00b0)")
ax3.set_xlabel("Frequency (Hz)")

ax4.semilogx(np.logspace(0,5,1000), hp_phase)
ax4.set_title('High pass phase')
ax4.set_ylabel("Phase difference (\u00b0)")
ax4.set_xlabel("Frequency (Hz)")

plt.show()

print(f"Low-pass Voltage gain magnitude: {abs(low_pass_filter(t_const,is_sweep=0, frequency=f_cutoff)):.5g}")
print(f"Low-pass Voltage gain in dB: {calculate_magnitude(low_pass_filter(t_const,is_sweep=0, frequency=f_cutoff)):.5g} dB")
print(f"Low-pass phase at cutoff: {calculate_phase(low_pass_filter(t_const,is_sweep=0, frequency=f_cutoff)):.5g}\u00b0")

print(f"High-pass Voltage gain magnitude: {abs(high_pass_filter(t_const,is_sweep=0, frequency=f_cutoff)):.5g}")
print(f"High-pass Voltage gain in dB: {calculate_magnitude(high_pass_filter(t_const,is_sweep=0, frequency=f_cutoff)):.5g} dB")
print(f"High-pass phase at cutoff: {calculate_phase(high_pass_filter(t_const,is_sweep=0, frequency=f_cutoff)):.5g}\u00b0")

