# 1.8 V common-source NMOS amplifier

An analog design project using a TSMC 180 nm NMOS model: from specifications and Python-assisted transistor sizing to hand calculations and LTspice DC, AC and transient analysis.

The main design lesson is the lower-cutoff correction. **Draft14**, the original design, gave a lower cutoff around **200 Hz** instead of the intended **100 Hz**. Increasing the input and output coupling capacitors in **Draft6** moved the lower edge toward the target. The notes and simulation screenshots document both designs.

## Design targets

| Parameter | Target or design choice |
|---|---:|
| Supply | 1.8 V |
| Midband voltage gain | Approximately 20 dB (10 V/V) |
| Lower cutoff | Approximately 100 Hz |
| Intended operating band | 100 Hz–100 kHz |
| DC power budget | 1 mW |
| Load resistance | 10 kΩ |
| Initial drain-current sizing target | Approximately 556 µA |
| Transient test input | 2 mV peak at 1 kHz |

The initial current target came from the power budget. The recorded DC operating current is about 457 µA; total supply power, including the gate divider, is about 0.835 mW.

## Work carried out

1. Selected a common-source NMOS amplifier with a gate-bias divider, drain and source resistors, coupling capacitors and a source-bypass capacitor.
2. Used parameters from the TSMC 180 nm model and Python-assisted **gm/ID sizing and a transit-frequency estimate** to choose the transistor size and design transconductance.
3. Calculated and selected the resistor and capacitor values, then checked the DC operating point in LTspice.
4. Compared the AC gain and frequency response with the design targets.
5. Investigated the lower-cutoff mismatch and revised the coupling capacitors.
6. Calculated and compared gate, drain, source and load voltages and currents, including phase, DC offsets, capacitor current and RC settling, against transient screenshots for both designs.

## What changed

| Item | Draft14: original | Draft6: corrected capacitors |
|---|---:|---:|
| Input capacitor CG | 24.7 nF | 123 nF |
| Output capacitor CD | 140.1 nF | 1 µF |
| Source bypass CS | 22.10 µF | 22.10 µF |
| Lower edge in the supplied AC plots | Around 200 Hz | Around 100 Hz |
| Supply, transistor size and resistors | Same | Same |

Both hand analyses use **gm = 8.340 mS and ro = 36 kΩ**. The frequency figures are approximate readings of the supplied plots; the [comparison](comparison.md) links the actual cursors.

## Explore the project

- [Design calculations](design-calculations.md) — specifications, Python sizing evidence, transistor and resistor choices.
- [Lower-cutoff correction](capacitor-revision.md) — why the original capacitor choices missed the target and how they changed.
- [Draft14 and Draft6 comparison](comparison.md) — DC, AC, transient currents and voltages, and time constants.
- [Handwritten notes](notes/README.md) and [additional calculations](notes/additional-collections.md).
- [Simulation screenshots](results/evidence.md) and [additional current plots](results/additional-evidence.md).
- [LTspice schematics and supplied model](simulations/README.md).

This is a simulation and calculation project. The original notes and screenshots are preserved; typed summaries distinguish design estimates from recorded simulation results.
