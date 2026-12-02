# Draft14 and Draft6: calculations and simulation evidence

**Draft14 is the original design. Draft6 is the corrected-capacitor design.** This comparison follows the author's hand calculations and supplied LTspice screenshots. Some older screenshots reuse a window title; the capacitor values identify the version.

The main result is the lower-cutoff correction from roughly **200 Hz to 100 Hz**, with the supply, transistor size and resistors unchanged.

## 1. Circuit values

| Parameter | Draft14: original | Draft6: corrected |
|---|---:|---:|
| VDD | 1.8 V | 1.8 V |
| W / L | 93.6 µm / 0.36 µm | Same |
| RG1 / RG2 | 182 kΩ / 100 kΩ | Same |
| RD / RS / RL | 1.4 kΩ / 218 Ω / 10 kΩ | Same |
| CG | 24.7 nF | 123 nF |
| CD | 140.1 nF | 1 µF |
| CS | 22.10 µF | 22.10 µF |
| Notebook gm | 8.340 mS | 8.340 mS |
| Notebook ro | 36 kΩ | 36 kΩ |
| Transient input | 2 mV peak, 1 kHz cosine | Same |

[Sizing and resistor calculations](design-calculations.md) · [Capacitor correction](capacitor-revision.md) · [Schematics and model](simulations/README.md)

## 2. DC operating point

Changing only ideal coupling capacitors does not change steady DC bias. The supplied operating-point screenshots for this comparison record approximately:

| Quantity | Value |
|---|---:|
| ID | 457.264 µA |
| VG | 0.638298 V |
| VS | 0.099684 V |
| VD | 1.15983 V |
| Gate-divider current | 6.383 µA, calculated |
| Total DC supply power | 0.835 mW, calculated including the divider |

[Draft14 DC](results/screenshots/draft14/02-op-alternate.png) · [Draft6 DC](results/screenshots/draft6/03-op-revised.png)

The 556 µA initial sizing target and the 457 µA recorded operating current are different quantities. The 8.340 mS and 36 kΩ values above are the shared notebook design estimates, not parameters extracted from these DC screenshots.

## 3. AC voltages and currents

The following table recalculates the notebook's steady-state equations with the **same gm and ro in both designs**. These are peak AC amplitudes at 1 kHz, excluding DC offsets; they are not new simulation runs.

| Quantity | Draft14 | Draft6 |
|---|---:|---:|
| Gate voltage | 1.990 mV | 2.000 mV |
| Source voltage | 0.1151 mV | 0.1157 mV |
| Gate-to-source voltage | 1.983 mV | 1.992 mV |
| Drain voltage | 19.667 mV | 19.734 mV |
| Output/load voltage | 19.541 mV | 19.731 mV |
| Input-capacitor current | 30.836 nA | 30.983 nA |
| MOS drain current | 15.991 µA | 16.068 µA |
| Drain-resistor current | 14.048 µA | 14.096 µA |
| Output-capacitor/load current | 1.954 µA | 1.973 µA |
| Source-resistor AC current | 0.528 µA | 0.531 µA |
| Source-capacitor current | 15.982 µA | 16.060 µA |

The original handwritten drain-current result is about 15.97 µA and its load-current result about 1.952 µA. Earlier corrected notes use rounded results around 16 µA and 2.05 µA. The table above applies consistent parameters and arithmetic to the two circuits; the handwritten working is preserved.

The derivation starts with gate voltage, then solves transistor current before calculating drain/source voltages, load current and output voltage. At the source, most AC current flows through CS, while RS carries DC plus a small AC ripple. CD and RL carry the same series-branch current. Current amplitudes alone cannot be added without accounting for phase.

[Original handwritten current derivation](notes/additional-collections.md#original-capacitors-247-nf-and-1401-nf) · [Corrected handwritten analysis](notes/README.md#startup-and-signal-flow-from-input-to-load) · [Full amplitudes and phases](results/shared-hand-model.md)

## 4. Transient screenshots for both designs

These are selected cursor readings from the supplied images. Each value is instantaneous, not necessarily the sinusoid's peak.

| Design | Trace | Cursor time | Reading | Evidence |
|---|---|---:|---:|---|
| Draft14 | MOS drain current | 8.995585 ms | 472.75693 µA, including DC | [Screenshot](results/screenshots/original-currents/10-mos-drain-later.png) |
| Draft14 | Load current | 15.469613 ms | 1.8692098 µA | [Screenshot](results/screenshots/original-currents/14-load-peak.png) |
| Draft14 | RS current | 50.166852 ms | 457.75097 µA, including DC | [Screenshot](results/screenshots/original-currents/15-rs-ripple.png) |
| Draft14 | CS current | 48.980716 ms | 15.371696 µA | [Screenshot](results/screenshots/original-currents/16-cs-current.png) |
| Draft6 | Gate voltage | 50 ms | 640.28822 mV, including DC | [Photo](notes/supplementary-pages/01.jpg) |
| Draft6 | RS current | 50.278707 ms | 457.74324 µA, including DC | [Photo](notes/supplementary-pages/02.jpg) |
| Draft6 | CS current | 49.972452 ms | 15.576913 µA | [Photo](notes/supplementary-pages/03.jpg) |
| Draft6 | RD current | 18 ms | 470.51317 µA, including DC | [Photo](notes/supplementary-pages/04.jpg) |
| Draft6 | Output voltage and CD current | 0–36 ms displayed | Waveforms; no numerical cursor | [Photo](notes/supplementary-pages/05.jpg) |

For example, subtracting the roughly 457 µA bias from a roughly 472 µA drain-current reading gives about 15 µA of signal current at that instant. The RS trace also confirms that the bypass capacitor does not carry literally all the AC current.

[All transient and DC screenshots](results/evidence.md) · [Additional traces and cursor details](results/additional-evidence.md)

## 5. Time constants and startup

| Quantity | Draft14 | Draft6 |
|---|---:|---:|
| Gate τ = RG × CG | 1.594 ms | 7.938 ms |
| Gate 5τ | 7.971 ms | 39.691 ms |
| Isolated output τ = [(RD ∥ ro) + RL] × CD | 1.590 ms | 11.348 ms |
| Isolated output 5τ | 7.949 ms | 56.738 ms |
| RS × CS | 4.818 ms | 4.818 ms |

The gate result assumes an ideal input source and negligible gate current. The output estimate assumes the source is at AC ground. RS × CS is a branch RC product, not the complete amplifier's source-node settling time.

The notes study steady sinusoids plus decaying startup terms. A single exponential describes an isolated first-order network; the complete amplifier can contain several decay terms. Increasing CG and CD improves low-frequency coupling but lengthens their associated RC time scales.

[Original time-constant work](notes/original-transient-20261129/IMG_20261129_125201.jpg) · [Corrected gate work](notes/original-pages/29-175944.jpg) · [Corrected output work](notes/original-pages/35-182249.jpg)

## 6. Frequency response

| Item | Draft14 | Draft6 |
|---|---:|---:|
| Input RC corner, calculated | 99.84 Hz | 20.05 Hz |
| Isolated output RC corner, calculated | 100.11 Hz | 14.03 Hz |
| Lower-edge cursor in supplied AC plot | 190.694 Hz | 101.83585 Hz |
| Gain at that cursor | 16.356329 dB | 16.472597 dB |

[Draft14 AC plot](results/screenshots/draft14/04-ac-low-frequency.png) · [Draft6 AC plot](results/screenshots/draft6/05-ac-revised.png)

The first plot's midband reference is about 19.64 dB, so its displayed lower-edge point is about 3.28 dB below that reference. The cursors support an approximate 200 Hz → 100 Hz improvement, rather than an exact three-decimal-place cutoff claim. An exact half-power crossing uses the same run's midband gain minus 3.0103 dB.

## Supporting files

Both designs have DC, AC and transient evidence and handwritten calculations. The [notebook index](notes/README.md), [additional collections](notes/additional-collections.md) and [image manifest](results/source-manifest.csv) locate the source material.

The optional [comparison helper](scripts/compare_designs.py) evaluates the notebook equations and regenerates the detailed amplitude/phase tables. It was added when assembling the documentation; it is not the author's original sizing script or a SPICE simulator. It uses the Python standard library only:

~~~bash
python scripts/compare_designs.py --write
~~~
