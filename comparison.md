# Original and corrected capacitor designs: complete comparison

This page preserves the historical calculations and simulation evidence assembled on 29 November 2026. For the 1 December reproducible bulk-grounded run, see [the new validation report](results/bulk-grounded/README.md). **Both designs already have handwritten AC and transient work.** The earlier claim that corrected-design calculations were missing was wrong.

Use **Original** and **Corrected** throughout this comparison. Older repository pages call these Version 1 and Version 2 respectively; design numbers used in conversation were different. The capacitor values identify the circuit reliably. “Corrected” here means the coupling capacitors were changed, not that the MOS bulk connection was changed.

## 1. Circuit and common assumptions

| Quantity | Original | Corrected |
|---|---:|---:|
| Supply | 1.8 V | Same |
| RG1 / RG2 | 182 kΩ / 100 kΩ | Same |
| RD / RS / RL | 1.4 kΩ / 218 Ω / 10 kΩ | Same |
| MOS W / L | 93.6 µm / 0.36 µm | Same |
| CG | 24.7 nF | 123 nF |
| CD | 140.1 nF | 1 µF |
| CS | 22.10 µF | 22.10 µF |
| Transient input | 2 mV peak, 1 kHz, cosine | Same |
| AC-analysis source magnitude | AC 1 | AC 1 |
| Shared hand gm | **8.340 mS** | **8.340 mS** |
| Shared hand ro | **36 kΩ** | **36 kΩ** |

Sources: [original circuit](notes/original-transient-20261129/IMG_20261129_124959.jpg), [parameter working](notes/original-transient-20261129/IMG_20261129_125658.jpg), [corrected circuit](notes/capacitor-correction/IMG_20261129_145652.jpg), [earlier corrected circuit](notes/original-pages/23-175808.jpg). Some handwritten substitutions round gm to 8.33 mS. The shared recalculation below uses the author's confirmed 8.340 mS.

These are notebook small-signal parameters, not a claim that gm was extracted from the displayed LTspice operating point. The older square-law script gives gm ≈ 7.865 mS and ro ≈ 42.74 kΩ. That is a **separate historical model**, retained in [the earlier worked notes](design-calculations.md) and [its output](results/analytical-values.txt); it is not one of these two capacitor designs.

## 2. DC values and capacitor voltages

The historical capacitor-comparison screenshots show the following common bias. Capacitors do not carry steady DC current in this ideal-capacitor circuit.

| Quantity | Original and corrected historical bias |
|---|---:|
| Gate VG | 0.638298 V |
| Source VS | 0.0996835 V |
| Drain VD | 1.15983 V |
| Output after CD | Approximately 0 V |
| ID = IRD = IRS at DC | 457.264 µA |
| Gate-divider current | 6.383 µA |
| Total supply power, including divider | Approximately 0.8346 mW |
| VCS, source to ground | Approximately 99.684 mV |
| VCD, drain to output | Approximately 1.15983 V |
| VCG, gate minus input, at the shown +2 mV source initial state | Approximately 636.298 mV |

[Original DC screenshot](results/screenshots/draft14/01-op.png) · [Corrected DC screenshot](results/screenshots/draft6/03-op-revised.png).

The supplied historical ASCs contain the previously documented floating-bulk connection. Separate **bulk-grounded DC screenshots now exist for both capacitor sets**: [original](results/screenshots/bulk-check/original-op.png) and [corrected](results/screenshots/bulk-check/corrected-op.png). They show about ID = 335.991 µA, VS = 73.246 mV and VD = 1.32961 V. These belong to a different wiring case. Do not combine their bias with the historical current plots or silently reuse the notebook gm/ro as extracted parameters for that case.

## 3. AC voltages and currents at 1 kHz

The table below is a fresh evaluation of the existing small-signal equations using **the same gm and ro in both designs**. It is not a new LTspice simulation. It includes finite ro between drain and source and omits body effect and internal MOS capacitances.

All entries are **peak AC amplitudes**, not peak-to-peak values and not total DC-plus-AC cursor values.

| Quantity | Original | Corrected |
|---|---:|---:|
| Gate voltage vg | 1.9901 mV | 1.9996 mV |
| Source voltage vs | 0.11510 mV | 0.11565 mV |
| Gate–source voltage vgs | 1.9829 mV | 1.9924 mV |
| Drain voltage vd | 19.6670 mV | 19.7337 mV |
| Load/output voltage vout | **19.5414 mV** | **19.7312 mV** |
| Input capacitor current iCG | 30.8357 nA | 30.9828 nA |
| MOS drain current id | 15.9911 µA | 16.0684 µA |
| Drain resistor current iRD | 14.0479 µA | 14.0955 µA |
| Output capacitor/load current iCD = iL | 1.95414 µA | 1.97312 µA |
| Source resistor AC current iRS | 0.52797 µA | 0.53053 µA |
| Source capacitor current iCS | 15.9823 µA | 16.0596 µA |
| Output voltage peak-to-peak | 39.0827 mVpp | 39.4624 mVpp |
| Voltage gain magnitude | 9.7707 V/V | 9.8656 V/V |
| Voltage gain magnitude | 19.7985 dB | 19.8825 dB |

The output is around **19–20 mV**, not 19–20 V. The drain node has an approximately 1.16 V DC offset; the load after CD has approximately zero DC offset.

[Full amplitude/phase table, including capacitor voltages](results/shared-hand-model.md) · [CSV](results/shared-hand-model.csv) · [Reproducible calculation](scripts/compare_designs.py).

### What was derived first?

There is no circular use of output voltage and load current. With phasors and s = jω:

$$Z_S=R_S\parallel\frac{1}{sC_S},\qquad Z_D=R_D\parallel\left(R_L+\frac{1}{sC_D}\right).$$

1. Find the gate voltage from the input network:
   $$\widetilde v_g=\widetilde v_{in}\frac{R_G}{R_G+1/(sC_G)}.$$
2. Solve the transistor equation for drain current:
   $$\widetilde i_d=\frac{g_m\widetilde v_g}{1+g_mZ_S+(Z_D+Z_S)/r_o}.$$
3. Find the drain and source voltages:
   $$\widetilde v_d=-\widetilde i_dZ_D,\qquad\widetilde v_s=\widetilde i_dZ_S.$$
4. Find the output-branch current from the drain voltage:
   $$\widetilde i_L=\frac{\widetilde v_d}{R_L+1/(sC_D)}.$$
5. Finally find the load voltage:
   $$\widetilde v_{out}=\widetilde i_LR_L.$$

The key distinction is **drain voltage before CD** versus **load voltage after CD**.

For current directions supply → drain, MOS drain → source, drain → load, and source → ground:

$$\widetilde i_{RD}=\widetilde i_d+\widetilde i_L,\qquad
\widetilde i_d=\widetilde i_{RS}+\widetilde i_{CS}.$$

These are phasor equations. Add complex currents, not their amplitudes alone. DC flows through RS; most of the 1 kHz source AC current flows through CS. The small iRS ripple remains, and is visible in the simulation.

## 4. Notebook results versus screenshot readings

| Evidence | Original | Corrected |
|---|---|---|
| Gate/input response | [November collection O01–O06 and O21](notes/additional-collections.md#original-capacitors-247-nf-and-1401-nf) | [Existing pages 23–30](notes/README.md#startup-and-signal-flow-from-input-to-load) |
| Drain/source/load hand work | [O07–O20](notes/additional-collections.md) | [Existing pages 31–38](notes/README.md#startup-and-signal-flow-from-input-to-load) |
| Representative written drain AC result | Approximately 19.644 mV, with id ≈ 15.97 µA | Earlier notes use approximately 20.5 mV and id ≈ 16 µA |
| Representative written load current | Approximately 1.952 µA | Earlier notes use approximately 2.05 µA |
| DC and frequency screenshots | Available | Available |
| Transient node/current simulation images identified by capacitor values | Available | Available: five screen photographs, CG = 123 nF and CD = 1 µF |

Sources for the written figures: [original drain current](notes/original-transient-20261129/IMG_20261129_125803.jpg), [original load current](notes/original-transient-20261129/IMG_20261129_125929.jpg), [corrected drain waveform](notes/original-pages/34-182243.jpg), [corrected load current](notes/original-pages/36-195437.jpg), [corrected drain current](notes/original-pages/38-200128.jpg). These are recorded notebook results, not all independently validated. The common-parameter table in Section 3 keeps the assumptions consistent instead of silently mixing older approximations.

Selected original-design simulation cursors:

| Trace | Time | Cursor reading | Interpretation |
|---|---:|---:|---|
| MOS drain current | 8.995585 ms | 472.75693 µA | Total current, including approximately 457.264 µA DC |
| CD current | 13.977901 ms | 1.8795481 µA | Instantaneous branch current |
| R5/load current | 15.469613 ms | 1.8692098 µA | Different time from CD cursor |
| RS current | 50.166852 ms | 457.75097 µA | DC plus small AC ripple |
| CS current | 48.980716 ms | 15.371696 µA | Capacitor current; no steady DC component |

[Open the matching screenshots and full cursor list](results/additional-evidence.md). For example, 472.75693 − 457.264 ≈ 15.493 µA is the drain-current departure from DC **at that cursor time**. It is not automatically the fitted sinusoidal amplitude. Similarly, 1.8692098 µA × 10 kΩ = 18.692098 mV is the load voltage at that instant.

Corrected-design simulation photographs also exist; their schematics clearly show CG = 123 nF and CD = 1 µF:

| Trace | Time | Cursor reading | Source |
|---|---:|---:|---|
| Gate V(n006) | 50 ms | 640.28822 mV | [Gate photo](notes/supplementary-pages/01.jpg) |
| Source V(n008) and I(RS); cursor on I(RS) | 50.278707 ms | 457.74324 µA | [Source/RS photo](notes/supplementary-pages/02.jpg) |
| I(CS) | 49.972452 ms | 15.576913 µA | [CS photo](notes/supplementary-pages/03.jpg) |
| I(RD) | 18 ms | 470.51317 µA | [RD photo](notes/supplementary-pages/04.jpg) |
| Output V(n004) and I(CD) | 0–36 ms displayed | No numerical cursor | [Output/CD photo](notes/supplementary-pages/05.jpg) |

These are instantaneous readings and waveform evidence, not fitted peak amplitudes. The output/CD photo uses opposite trace signs; check the capacitor current reference direction before comparing signed currents. The previous statement that corrected transient images were missing was incorrect.

## 5. Time constants and startup

| Quantity | Original | Corrected | Status |
|---|---:|---:|---|
| Gate τ = RG CG | 1.5941 ms | 7.9383 ms | Valid for the ideal input network |
| Gate 5τ | 7.9706 ms | 39.6915 ms | 0.674% of that exponential term remains |
| Isolated output τ = [(RD ∥ ro) + RL] CD | 1.5898 ms | 11.3476 ms | Source assumed at AC ground |
| Isolated output 5τ | 7.9490 ms | 56.7380 ms | Same approximation |
| RS CS | 4.8178 ms | 4.8178 ms | Branch RC product; not the active source-node settling time |
| Handwritten transient expressions | Present | Present | Retained for review |
| Three-pole startup using the shared gm/ro and stated initial state | Calculated | Calculated | [Reproducible linear model](scripts/startup_model.py) and [pole/coefficient data](results/shared-startup.json); historical waveform-by-waveform matching remains separate |

Larger CG and CD reduce coupling loss at low frequency and increase the associated RC time scales. CS stays the same, but this does not mean the complete source waveform is identical: it is driven by the rest of the circuit.

The notebook teaching form is DC + steady sinusoid + A exp(−t/τ). It is useful for an isolated first-order network. In the complete amplifier, more than one decay term can appear. The older script already explores multiple poles for its **different parameter set**. Those older results are retained as historical analysis. The new [shared-parameter startup calculation](results/shared-startup.json) uses gm = 8.340 mS, ro = 36 kΩ and a cosine source initialized at its +2 mV starting value. It does not silently substitute the older square-law parameters. Exact matching to a historical waveform requires that run’s initial conditions and raw data.

## 6. Frequency-response evidence

| Item | Original | Corrected |
|---|---:|---:|
| Input RC corner, shared hand model | 99.839 Hz | 20.049 Hz |
| Isolated output RC corner, shared hand model | 100.110 Hz | 14.025 Hz |
| Historical lower-edge cursor | 190.694 Hz at 16.356329 dB | 101.83585 Hz at 16.472597 dB |
| Another original lower-edge capture | 205.15247 Hz at 16.750579 dB | — |
| Historical upper-edge cursor | 1.9696181 GHz at 16.565821 dB | 1.9342689 GHz at 16.640174 dB |

[Earlier AC evidence](results/evidence.md) · [Additional AC screenshots](results/additional-evidence.md).

The overall lower cutoff moved from roughly 200 Hz toward roughly 100 Hz. Each cursor is a recorded point, not an exact cutoff simply because of its displayed precision. For an exact half-power crossing, subtract 3.0103 dB from the midband gain of that same run. The source-bypass network also affects the total response. The GHz readings are historical simulator results, not measurements of transistor fT.

## 7. What is complete and what remains

| Work | Status |
|---|---|
| Preserve original and corrected circuit history | Complete in the indexed evidence |
| Assemble new notes and screenshots | Complete: 30 additional notebook photos and 35 simulation images |
| Recognize existing corrected-design AC/transient work | Complete; pages 23–38 linked explicitly |
| Shared-gm/ro steady-state AC comparison | Calculated and checked against KCL and an independent nodal solve |
| Separate DC offsets, AC amplitudes and cursor readings | Complete in these tables |
| Preserve both bulk-grounded DC checks separately | Complete |
| Identify corrected-capacitor transient evidence alongside its notebook work | Complete: five screen photographs linked; exact waveform fitting remains open |
| Correct typed arithmetic and derive multi-pole startup | [Corrections recorded](results/technical-corrections.md); shared-model poles and initial-state coefficients calculated; original photos preserved |
| Extract BSIM parameters and find same-run half-power crossings | Complete for the [new bulk-grounded ngspice cases](results/bulk-grounded/README.md); not a retroactive rerun of historical floating-bulk screenshots |

No LTspice rerun was performed for this assembly. New ngspice operating-point, AC and transient runs were added on 1 December in the separate bulk-grounded report. The historical schematics, notebook photos and older analytical model are preserved. [The source manifest](results/source-manifest.csv) maps each added image to its original filename and SHA-256 checksum.

Reproduce the common-parameter tables with:

```bash
python scripts/compare_designs.py --write
```
