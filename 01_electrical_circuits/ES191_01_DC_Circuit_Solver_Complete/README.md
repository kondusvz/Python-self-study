# ES191.01 — General-Purpose DC Circuit Solver

A Python nodal-analysis project for resistive networks with independent grounded DC voltage sources. The same circuit solver handles the three assignment test networks without changing its mathematical algorithm.

## Requirements

- Python 3.10+
- NumPy
- Matplotlib (for the optional annotated Test C circuit diagram)

Install using `python -m pip install -r requirements.txt`.

## Run

From this directory:

```bash
python main.py
python -m unittest -v test_solver.py
```

The program prints node voltages, resistor voltage drops, signed currents, dissipation, source power, KCL residuals, linear-system residuals and energy-balance checks. It generates `test_c_annotated.png`.

## Files

- `circuit_calculation.py`: independent, reusable numerical solver and result data structures.
- `main.py`: hardcoded circuit descriptions, report formatting, diagram generation and verification status.
- `test_solver.py`: nine automated regression and invalid-input tests.
- `test_c_annotated.png`: generated schematic with solved node-A voltage.

## Circuit data representation

Circuit configurations contain two structures:

```python
fixed_voltages = {0: 0.0, 1: 12.0}
resistors = [("R1", 1, 2, 1000), ("R2", 2, 0, 2000)]
```

For each resistor tuple, the fields are `(name, start_node, end_node, resistance_ohms)`. Node `0` is ground. A non-ground entry in `fixed_voltages` represents an ideal DC voltage source between that node and ground, with positive polarity at the node when the voltage is positive. The node and resistor IDs are independent of schematic coordinates.

`solve_dc_circuit(resistors, fixed_voltages)` returns a `CircuitResult`. Positive resistor currents flow from their first node towards their second node. Positive source power denotes *delivered* power; negative denotes *absorbed* power.

## Reference results

| Circuit | Unknown voltages | Resistor dissipation | Net source power | Verification |
|---|---|---:|---:|---|
| A | Node 2 = 8 V | 48 mW | 48 mW | PASS |
| B | Node 2 = 6.666667 V; Node 3 = 4.444444 V | 33.333333 mW | 33.333333 mW | PASS |
| C | Node 2 = 5 V | 50 mW | 50 mW | PASS |

For Test C, `V(node 2) = V(node 3) = 5 V`, so R2 carries zero current and the 5 V source exchanges zero power.

## Verification strategy

Nodal analysis assembles the conductance matrix `A` and source vector `b` from KCL, then solves `A x = b` using `numpy.linalg.solve`. Each resistor's current is computed from the solved node voltages and its resistance. The algebraic sum of currents leaving every **unknown** node is independently calculated and reported as its KCL residual. The maximum absolute matrix residual `|A x - b|` is also reported.

The current leaving every fixed-voltage source node through the resistor network determines the source current and its signed delivered power. The sum of delivered source powers must equal total dissipated resistor power. Pass conditions require KCL and linear residuals below 1 µA and the power-balance difference within 0.1% of the comparison power magnitude (with a very small absolute floor for zero-power networks).

The test suite independently verifies the voltage divider, KCL for the two unknown nodes in Test B, and the multi-source case. It also tests invalid inputs and a network with only fixed nodes.

## Invalid inputs and limitations

The solver rejects missing/nonzero ground, nonpositive/nonfinite resistances, bad resistor entries, duplicate resistor names, and floating unknown-node networks. Numerical singularities are reported as errors.

Because nodes are **inferred from the resistor tuples**, the solver cannot distinguish an accidental but otherwise valid node number from an intended connection: an explicit list of declared nodes would be needed to enforce that check. Similarly, a Python dictionary cannot contain duplicate keys, so conflicting fixed-voltage declarations to the *same* node are overwritten by Python before reaching the solver; validation would require a different representation of source declarations.

This version does not support AC, inductors, capacitors, independent current sources, dependent sources, or floating voltage sources connected between two non-ground nodes. It assumes steady-state DC and ideal voltage sources. The circuit diagram is a specific presentation for Test C, not an automatic layout engine.

## Engineering discussion (approx. 150 words)

Nodal analysis converts circuit connectivity into a linear system through conductance contributions, allowing one numerical solver to analyse several resistive network topologies. The three test cases span a simple series divider, two coupled unknown nodes, and multiple independent grounded voltage sources. Their solved branch currents satisfy KCL within floating-point rounding, and the source power delivered matches the power dissipated by the resistors. These tests are more informative than voltage values alone because they independently check physical conservation laws. The program separates circuit descriptions from its solver, making additional resistor networks relatively easy to configure. Input validation prevents several misleading results, particularly invalid resistances and electrically floating nodes. However, the implementation assumes ideal grounded voltage sources and linear resistors, and does not address nonlinear behaviour, frequency dependence, or general floating voltage sources. A future version could introduce explicit component/node records, automated schematic layout, additional source types and a more extensive test suite.
