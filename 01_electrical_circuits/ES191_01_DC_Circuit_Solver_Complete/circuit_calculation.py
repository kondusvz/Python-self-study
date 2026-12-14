"""Reusable nodal-analysis engine for grounded-source resistive DC circuits."""

from collections import deque
from dataclasses import dataclass
from math import isfinite

import numpy as np


@dataclass(frozen=True)
class ResistorResult:
    name: str
    node_a: int
    node_b: int
    resistance_ohms: float
    voltage_v: float  # V(node_a) - V(node_b)
    current_a: float  # Positive from node_a towards node_b
    power_w: float    # Nonnegative power dissipated


@dataclass
class CircuitResult:
    node_voltages: dict[int, float]
    resistors: list[ResistorResult]
    source_power_delivered_w: dict[int, float]
    kcl_residual_a: dict[int, float]
    linear_residual_a: float
    power_balance_error_w: float

    @property
    def resistor_power_w(self) -> float:
        return sum(r.power_w for r in self.resistors)

    @property
    def net_source_power_w(self) -> float:
        return sum(self.source_power_delivered_w.values())


def solve_dc_circuit(resistors, fixed_voltages) -> CircuitResult:
    """Solve a passive resistor network with grounded independent voltage sources.

    ``resistors``: iterable of (name, node_a, node_b, resistance_ohms).
    ``fixed_voltages``: mapping {node_number: voltage_v}; ground MUST be {0: 0}.
    Each non-ground fixed node represents a voltage source relative to ground.
    Currents are positive node_a -> node_b. Source power is positive when delivered.
    """
    if not isinstance(fixed_voltages, dict) or 0 not in fixed_voltages:
        raise ValueError('A ground reference must be defined as node 0 at 0 V.')
    for node, voltage in fixed_voltages.items():
        if not isinstance(node, int) or isinstance(node, bool) or node < 0:
            raise ValueError('Node identifiers must be nonnegative integers.')
        if not isinstance(voltage, (int, float)) or not isfinite(voltage):
            raise ValueError(f'Invalid fixed voltage for node {node}.')
    if fixed_voltages[0] != 0:
        raise ValueError('Ground node 0 must be exactly 0 V.')

    components = list(resistors)
    names = set()
    nodes = set(fixed_voltages)
    adjacency = {node: set() for node in nodes}
    for entry in components:
        if len(entry) != 4:
            raise ValueError('Each resistor needs (name, node_a, node_b, resistance).')
        name, a, b, resistance = entry
        if not isinstance(name, str) or not name or name in names:
            raise ValueError(f'Resistor name {name!r} is empty or duplicated.')
        names.add(name)
        if any(not isinstance(n, int) or isinstance(n, bool) or n < 0 for n in (a, b)):
            raise ValueError(f'Invalid node identifier in resistor {name}.')
        if a == b:
            raise ValueError(f'Resistor {name} connects a node to itself.')
        if not isinstance(resistance, (int, float)) or not isfinite(resistance) or resistance <= 0:
            raise ValueError(f'Resistor {name} must have finite positive resistance.')
        nodes.update((a, b))
        adjacency.setdefault(a, set()).add(b)
        adjacency.setdefault(b, set()).add(a)

    # Each unknown must have a resistive path to at least one fixed-voltage node.
    reachable = set(fixed_voltages)
    queue = deque(reachable)
    while queue:
        for neighbor in adjacency.get(queue.popleft(), ()):
            if neighbor not in reachable:
                reachable.add(neighbor)
                queue.append(neighbor)
    if nodes - reachable:
        raise ValueError(f'Floating / unconstrained nodes: {sorted(nodes - reachable)}')

    unknown = sorted(nodes - set(fixed_voltages))
    index = {node: i for i, node in enumerate(unknown)}
    A = np.zeros((len(unknown), len(unknown)), dtype=float)
    b = np.zeros(len(unknown), dtype=float)

    for _, a, c, resistance in components:
        conductance = 1.0 / resistance
        for node, neighbor in ((a, c), (c, a)):
            if node not in index:
                continue
            i = index[node]
            A[i, i] += conductance
            if neighbor in index:
                A[i, index[neighbor]] -= conductance
            else:
                b[i] += conductance * fixed_voltages[neighbor]

    try:
        solution = np.linalg.solve(A, b) if unknown else np.array([])
    except np.linalg.LinAlgError as exc:
        raise ValueError('Circuit matrix is singular or ill-posed.') from exc
    if not np.all(np.isfinite(solution)):
        raise ValueError('Numerical solution contains non-finite node voltages.')
    voltages = {**{k: float(v) for k, v in fixed_voltages.items()},
                **{node: float(value) for node, value in zip(unknown, solution)}}
    resistor_results = []
    # Signed sum of resistor currents LEAVING each node.
    leaving = {node: 0.0 for node in nodes}
    for name, a, c, resistance in components:
        voltage = voltages[a] - voltages[c]
        current = voltage / resistance
        leaving[a] += current
        leaving[c] -= current
        resistor_results.append(ResistorResult(
            name, a, c, float(resistance), voltage, current, current * current * resistance
        ))

    # Fixed-voltage sources must supply exactly the resistor current leaving their nodes.
    # A source whose node is at 0 V contributes 0 W even if it carries current.
    source_delivered = {
        node: voltages[node] * leaving[node]
        for node in fixed_voltages if node != 0
    }
    resistor_power = sum(item.power_w for item in resistor_results)
    return CircuitResult(
        node_voltages=voltages,
        resistors=resistor_results,
        source_power_delivered_w=source_delivered,
        kcl_residual_a={node: leaving[node] for node in unknown},
        linear_residual_a=float(np.max(np.abs(A @ solution - b))) if unknown else 0.0,
        power_balance_error_w=sum(source_delivered.values()) - resistor_power,
    )
