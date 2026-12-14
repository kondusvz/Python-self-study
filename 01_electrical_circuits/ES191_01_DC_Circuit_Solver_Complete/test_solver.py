"""Run with: python -m unittest -v test_solver.py"""
import unittest

from circuit_calculation import solve_dc_circuit
from main import CIRCUITS


class CircuitTests(unittest.TestCase):
    def test_A_reference_values(self):
        c = CIRCUITS['A']
        r = solve_dc_circuit(c['resistors'], c['fixed_voltages'])
        self.assertAlmostEqual(r.node_voltages[2], 8)
        self.assertAlmostEqual(r.resistors[0].current_a, .004)
        self.assertAlmostEqual(r.resistor_power_w, .048)

    def test_B_independent_kcl(self):
        c = CIRCUITS['B']
        r = solve_dc_circuit(c['resistors'], c['fixed_voltages'])
        va, vb = r.node_voltages[2], r.node_voltages[3]
        self.assertAlmostEqual((va-10)/1000 + (va-vb)/2000 + va/3000, 0, places=12)
        self.assertAlmostEqual((vb-va)/2000 + vb/4000, 0, places=12)
        self.assertAlmostEqual(r.power_balance_error_w, 0, places=12)

    def test_C_two_sources(self):
        c = CIRCUITS['C']
        r = solve_dc_circuit(c['resistors'], c['fixed_voltages'])
        self.assertAlmostEqual(r.node_voltages[2], 5)
        self.assertAlmostEqual(r.net_source_power_w, r.resistor_power_w, places=12)
        self.assertAlmostEqual(sum(r.kcl_residual_a.values()), 0, places=12)

    def test_invalid_resistance(self):
        with self.assertRaisesRegex(ValueError, 'positive resistance'):
            solve_dc_circuit([('R1', 1, 0, 0)], {0: 0, 1: 12})

    def test_missing_ground(self):
        with self.assertRaisesRegex(ValueError, 'ground reference'):
            solve_dc_circuit([('R1', 1, 2, 1000)], {1: 12})

    def test_ground_not_zero(self):
        with self.assertRaisesRegex(ValueError, 'exactly 0 V'):
            solve_dc_circuit([], {0: 1})

    def test_floating_network(self):
        with self.assertRaisesRegex(ValueError, 'Floating'):
            solve_dc_circuit([('R1', 2, 3, 1000)], {0: 0, 1: 12})

    def test_duplicate_names(self):
        with self.assertRaisesRegex(ValueError, 'duplicated'):
            solve_dc_circuit([('R1', 1, 0, 1000), ('R1', 1, 0, 2000)], {0: 0, 1: 12})

    def test_only_fixed_nodes(self):
        r = solve_dc_circuit([('R1', 1, 0, 1000)], {0: 0, 1: 12})
        self.assertEqual(r.kcl_residual_a, {})
        self.assertAlmostEqual(r.net_source_power_w, .144)


if __name__ == '__main__':
    unittest.main()
