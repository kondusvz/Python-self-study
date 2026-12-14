# EEE & Python Self-Study — Assignment Roadmap

A practical, self-directed programme based on **13 University of Warwick EEE modules**, comprising **21 original study assignments**. These are **not official Warwick coursework**.

**Purpose:** Rebuild engineering understanding from first principles, develop independent programming skills, verify models against physical and mathematical expectations, and document work clearly.

## Current position

- **ES191.01 — General-Purpose DC Circuit Solver:** Closed. A full reference implementation was supplied to finish the exercise; do not treat the complete reference solution as independently written work.
- **ES191.02 — AC Impedance & Power Analysis:** **In progress**. Continue from `01_electrical_circuits/02_AC_Analysis.py`.
- **Assignments 03–21:** Planned, not started.

> **Numbering note:** The 01–21 numbers below are for the cross-module Warwick-inspired roadmap. They are separate from the earlier RC/RLC **Assignments 01–07**, which are a different, already completed learning sequence.
>
> **Workflow:** One assignment at a time. Do not start the next assignment automatically. The briefs below are outlines; detailed requirements and verification criteria can be agreed when each assignment starts.

## Year 1 — Foundations

### ES191 — Electrical and Electronic Circuits

- [x] **01. General-Purpose DC Circuit Solver** — Use nodal analysis to solve configurable resistive DC networks with one or more grounded voltage sources. Report node voltages, branch currents, component powers, KCL residuals and power balance. **Closed with a supplied reference solution.**
- [ ] **02. AC Impedance & Power Analysis** — Analyse a sinusoidally driven **series RLC circuit** over frequency. Calculate complex impedance, phase, RMS current, power factor, real/reactive/apparent power and resonance; compare different resistance values. **In progress.**

### ES193 — Engineering Mathematics

- [ ] **03. Engineering Mathematics Toolkit** — Create and verify small numerical tools for linear systems, complex-number calculations and calculus applications relevant to engineering. Compare numerical results with analytical checks.

### ES197 — Systems Modelling, Simulation and Computation

- [ ] **04. Thermal-System Simulation** — Derive a lumped thermal model from energy balance, simulate transient temperature, and investigate how physical parameters change the response.

## Year 2 — Devices, Systems and Software

### ES2D6 — Semiconductor Materials and Devices

- [ ] **05. Diode Characterisation** — Model the nonlinear current–voltage relationship of a diode, investigate temperature or parameter sensitivity, and compare model behaviour with expected device characteristics.
- [ ] **06. Solar-Cell Modelling** — Develop a photovoltaic I–V/P–V model, locate the maximum-power point and investigate changes in irradiance and temperature.

### ES2C7 — Engineering Mathematics and Data Analytics

- [ ] **07. State-Space Modelling & Stability** — Formulate an engineering dynamic system in state-space form; analyse eigenvalues, stability and time response, then verify through simulation.
- [ ] **08. Engineering Sensor-Data Analysis** — Import, clean, visualise and analyse measured or realistic sensor data; quantify noise, errors, trends and any relevant uncertainty.

### ES2C6 — Electromechanical System Design

- [ ] **09. DC Motor Dynamics** — Derive an electromechanical motor model coupling voltage, current, torque and speed; simulate start-up and changing load conditions.
- [ ] **10. Closed-Loop Motor Speed Controller** — Add feedback control to a DC motor model, test setpoint tracking and disturbance rejection, and evaluate stability and performance.

### ES2C0 — Analogue Electronic Design

- [ ] **11. Transistor Amplifier** — Analyse a transistor amplifier's bias, operating point and small-signal response; compare theoretical expectations with simulation.
- [ ] **12. Sensor Signal Conditioning** — Design and analyse an analogue conditioning chain for a sensor, including appropriate gain, offset and filtering; check output range and limitations.

### ES2C4 — Computer Architecture and Systems

- [ ] **13. Embedded C Data Acquisition** — Build a simple microcontroller-oriented acquisition program in **C**, with sampling, basic processing and a way to inspect or transmit readings; test against known inputs.

### ES2H5 — Signal Processing

- [ ] **14. DSP & Noise Removal** — Construct a noisy-signal analysis and filtering exercise, examine time/frequency-domain behaviour, and quantify what filtering preserves or distorts.

## Year 3 — Specialist Engineering

### ES3E0 — Power Electronics

- [ ] **15. Buck Converter** — Derive and simulate a DC–DC buck converter, including switching/averaged behaviour, ripple and the effect of load or duty cycle.
- [ ] **16. Inverter Harmonics** — Model a DC–AC inverter waveform, examine harmonic content and evaluate how switching strategy or filtering changes output quality.

### ES3B2 — Digital Systems Design

- [ ] **17. Verilog UART** — Implement and test a UART transmitter/receiver in **Verilog**, focusing on timing, state machines and simulation-based verification.
- [ ] **18. Pipelined Digital Arithmetic** — Design a pipelined arithmetic block in **Verilog**, comparing latency, throughput and implementation trade-offs; verify with testbenches.

### ES335 — Communications Systems

- [ ] **19. Digital Modulation, Noise & BER** — Simulate a digital communication link, add channel noise, recover symbols and examine bit-error rate as a function of signal-to-noise ratio.

### ES3E7 — Power Systems and Electrical Machines

- [ ] **20. Power-System Load Flow** — Represent a small electrical network and determine bus voltages and power flows, checking consistency with the network equations.
- [ ] **21. Three-Phase Fault & Protection Analysis** — Analyse fault conditions in a three-phase system, estimate fault currents and investigate basic protection or fault-detection criteria.

## Standard for completed assignments

Aim for a small, understandable project rather than an unnecessarily elaborate one. Each submission should ideally include:

- [ ] Clear engineering problem statement and assumptions.
- [ ] Governing equations derived or explained from first principles.
- [ ] Source code that can be run and explained independently.
- [ ] Suitable plots or numerical outputs, with units.
- [ ] Verification against an analytical result, limiting case, physical law or independent reference.
- [ ] A concise README and a short engineering discussion of results and limitations.

**Preferred tools:** Python, NumPy and Matplotlib for numerical engineering work. Use C or Verilog where the subject requires it. OOP is optional, not a requirement for every assignment.

## Optional ideas — not part of the 21-assignment sequence

These remain parked until explicitly chosen:

- **Interactive circuit builder:** Add schematic rendering with Schemdraw and eventually a simple interactive circuit-construction interface on top of a separate solving engine.
- **Half-wave rectifier with capacitor smoothing:** An earlier proposed standalone simulation exercise; distinct from the numbered roadmap.
- **Dissertation code study:** Understand, debug and independently reimplement selected parts of the LLM-based feature-engineering benchmark, separately from the EEE assignments.

---

*Roadmap prepared December 2026. Status reflects the current study conversation; update checkboxes as work progresses.*
