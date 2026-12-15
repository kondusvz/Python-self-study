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
 

def calculate_RLC_response(resolution, simulation_duration, supply_voltage, resistance, capacitance, inductance):

    capacitor_voltages = np.zeros((len(resistance), resolution))
    inductor_currents = np.zeros((len(resistance), resolution))
    
    intervals = resolution - 1
    time_step = simulation_duration/intervals
    
    
    for n in range(len(resistance)):
        for t in range(intervals):
            capacitor_voltages[n, t + 1] = capacitor_voltages[n, t] + time_step * ((inductor_currents[n, t])/capacitance)
            
            inductor_currents[n, t + 1] = inductor_currents[n, t] + (time_step * 
                (
                    supply_voltage - (inductor_currents[n, t] * resistance[n]) - capacitor_voltages[n, t]
                )
                / 
                (
                    inductance
                )
            )
    
    return capacitor_voltages, inductor_currents


def calculate_overshoot(peak_value, final_value, initial_value): 
    return ((peak_value - final_value) / (final_value - initial_value))


def solve_dc_circuit(resistors, fixed_voltages):
    """Solve unknown node voltages using nodal analysis."""

    # Identify every node in the circuit
    nodes = set(fixed_voltages)

    for name, node_a, node_b, resistance in resistors:
        nodes.add(node_a)
        nodes.add(node_b)

    # Find nodes whose voltages are unknown
    unknown_nodes = sorted(nodes - set(fixed_voltages))

    # Assign each unknown node an equation index
    node_index = {
        node: index
        for index, node in enumerate(unknown_nodes)
    }

    # Construct the linear system A*x = b
    count = len(unknown_nodes)
    A = np.zeros((count, count))
    b = np.zeros(count)

    for name, node_a, node_b, resistance in resistors:

        conductance = 1 / resistance

        for current_node, other_node in [
            (node_a, node_b),
            (node_b, node_a)
        ]:
            if current_node not in node_index:
                continue

            row = node_index[current_node]
            A[row, row] += conductance

            if other_node in node_index:
                column = node_index[other_node]
                A[row, column] -= conductance
            else:
                b[row] += conductance * fixed_voltages[other_node]

    # Solve for unknown node voltages
    solution = np.linalg.solve(A, b)

    # Combine known and calculated voltages
    node_voltages = dict(fixed_voltages)

    for node, voltage in zip(unknown_nodes, solution):
        node_voltages[node] = float(voltage)

    return node_voltages


def lin_solver(a,b): 
    
    adim = len(a)
    
    vals = np.eye(adim)
    for x in range(adim):
        vals[x] = a[x] / b[x]
        print(vals)
    if np.all(vals) == True: 
        return "Linearly dependent"
    A = np.linalg.inv(a)
    x = A @ b 
    return True