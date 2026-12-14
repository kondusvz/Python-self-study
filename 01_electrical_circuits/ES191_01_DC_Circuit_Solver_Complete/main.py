"""ES191.01 — test circuits, numerical verification, and labelled circuit drawing."""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

from circuit_calculation import solve_dc_circuit

CIRCUITS = {
    'A': {
        'fixed_voltages': {0: 0.0, 1: 12.0},
        'resistors': [('R1', 1, 2, 1000), ('R2', 2, 0, 2000)],
    },
    'B': {
        'fixed_voltages': {0: 0.0, 1: 10.0},
        'resistors': [('R1', 1, 2, 1000), ('R2', 2, 3, 2000),
                      ('R3', 2, 0, 3000), ('R4', 3, 0, 4000)],
    },
    'C': {
        'fixed_voltages': {0: 0.0, 1: 10.0, 3: 5.0},
        'resistors': [('R1', 1, 2, 1000), ('R2', 2, 3, 2000), ('R3', 2, 0, 1000)],
    },
}


def report(name, result):
    print(f'\n{"=" * 62}\nTEST {name} — DC CIRCUIT ANALYSIS\n{"=" * 62}')
    print('Node voltages:')
    for node, voltage in sorted(result.node_voltages.items()):
        print(f'  Node {node:<3}: {voltage:>12.6f} V')
    print('\nResistors (positive current = node_a -> node_b):')
    print(f'  {"Name":<5} {"Direction":<12} {"Voltage (V)":>12} {"Current (mA)":>15} {"Power (mW)":>13}')
    for item in result.resistors:
        direction = f'{item.node_a}->{item.node_b}'
        print(f'  {item.name:<5} {direction:<12} {item.voltage_v:>12.6f} {item.current_a*1e3:>15.6f} {item.power_w*1e3:>13.6f}')
    print('\nSource power (positive = delivered; negative = absorbed):')
    for node, power in sorted(result.source_power_delivered_w.items()):
        print(f'  Source at node {node}: {power*1e3:+.6f} mW')
    print('\nVerification:')
    for node, residual in sorted(result.kcl_residual_a.items()):
        print(f'  KCL residual, node {node}: {residual:.3e} A')
    max_kcl = max((abs(x) for x in result.kcl_residual_a.values()), default=0.)
    print(f'  Maximum KCL residual:   {max_kcl:.3e} A')
    print(f'  Linear-system residual: {result.linear_residual_a:.3e} A')
    print(f'  Resistor power:         {result.resistor_power_w*1e3:.6f} mW')
    print(f'  Net source power:       {result.net_source_power_w*1e3:.6f} mW')
    print(f'  Power balance error:    {result.power_balance_error_w:.3e} W')
    tolerance = max(1e-12, 0.001 * max(result.resistor_power_w, abs(result.net_source_power_w)))
    passed = (max_kcl < 1e-6 and result.linear_residual_a < 1e-6
              and abs(result.power_balance_error_w) <= tolerance)
    print(f'  Verification:           {"PASS" if passed else "FAIL"}')
    return passed


def draw_circuit_c(result, filename):
    """Annotated schematic of Circuit C; drawing is presentation, not analysis input."""
    fig, ax = plt.subplots(figsize=(10, 5.5))
    ax.set_aspect('equal')
    ax.axis('off')

    def wire(x1, y1, x2, y2):
        ax.plot([x1, x2], [y1, y2], color='#27364a', lw=2.2)

    def resistor(x, y, horizontal, label):
        if horizontal:
            ax.add_patch(Rectangle((x-0.35, y-0.13), .7, .26, facecolor='white', edgecolor='#27364a', linewidth=2))
            ax.text(x, y+.30, label, ha='center', fontsize=10)
        else:
            ax.add_patch(Rectangle((x-.13, y-.35), .26, .7, facecolor='white', edgecolor='#27364a', linewidth=2))
            ax.text(x+.24, y, label, va='center', fontsize=10)

    # R1: left source node -> middle A; R2: middle A -> right source node.
    wire(-2.4, 1, -1.5, 1); wire(-.8, 1, 0, 1)
    wire(0, 1, .8, 1); wire(1.5, 1, 2.4, 1)
    resistor(-1.15, 1, True, 'R1 = 1 kΩ')
    resistor(1.15, 1, True, 'R2 = 2 kΩ')
    # R3: node A to ground.
    wire(0, 1, 0, .35); wire(0, -.35, 0, -1.5)
    resistor(0, 0, False, 'R3 = 1 kΩ')
    # Two ideal voltage sources with positive terminals uppermost.
    for x, voltage, label in ((-2.4, 10, 'V1'), (2.4, 5, 'V2')):
        wire(x, 1, x, .3)
        ax.add_patch(Circle((x, 0), .3, fill=False, edgecolor='#27364a', linewidth=2))
        ax.text(x, +.12, '+', ha='center', va='center', fontsize=15)
        ax.text(x, -.12, '−', ha='center', va='center', fontsize=15)
        ax.text(x+(.42 if x > 0 else -.42), 0, f'{label} = {voltage} V',
                ha='left' if x > 0 else 'right', va='center', fontsize=11)
        wire(x, -.3, x, -1.5)
        wire(x, -1.5, 0, -1.5)
    wire(-.25, -1.5, .25, -1.5)
    for width, height in ((.44, -1.63), (.32, -1.72), (.18, -1.81)):
        wire(-width / 2, height, width / 2, height)
    ax.text(0.12, 1.12, f'A = {result.node_voltages[2]:.3f} V', fontsize=12, fontweight='bold')
    for x in (-2.4, 0, 2.4):
        ax.plot(x, 1, 'o', color='#27364a', markersize=5)
    ax.set_xlim(-4.2, 4.2); ax.set_ylim(-2.2, 1.85)
    ax.set_title('Test C — Multiple-source resistive circuit', fontweight='bold')
    fig.tight_layout()
    fig.savefig(filename, dpi=170, bbox_inches='tight')
    plt.close(fig)


def main():
    results = {}
    for name, config in CIRCUITS.items():
        result = solve_dc_circuit(config['resistors'], config['fixed_voltages'])
        assert report(name, result), f'Test {name} verification failed'
        results[name] = result
    path = Path(__file__).parent / 'test_c_annotated.png'
    draw_circuit_c(results['C'], path)
    print(f'\nGenerated schematic: {path}')


if __name__ == '__main__':
    main()
