# 1.8 V common-source NMOS amplifier

This project follows one amplifier through its original and corrected coupling-capacitor designs. It brings together handwritten calculations, LTspice circuit files, screenshots and reproducible hand-model calculations.

**Start with the [complete comparison](comparison.md): circuit values, DC bias, AC voltages and currents, time constants, simulation readings, and what remains to verify.** Both designs already have handwritten AC and transient work.

## The two designs

| Part or parameter | Original | Corrected |
|---|---:|---:|
| Input capacitor CG | 24.7 nF | 123 nF |
| Output capacitor CD | 140.1 nF | 1 µF |
| Source capacitor CS | 22.10 µF | 22.10 µF |
| Shared hand-analysis gm | 8.340 mS | 8.340 mS |
| Shared hand-analysis ro | 36 kΩ | 36 kΩ |
| Supply, resistors and transistor size | Same 1.8 V amplifier | Same |

The goal was about 20 dB gain, a lower cutoff near 100 Hz, operation through 100 kHz and DC power below 1 mW with a 10 kΩ load. The original coupling capacitors gave a lower cutoff around 200 Hz in the historical simulations. Increasing CG and CD moved it toward 100 Hz. The associated RC time scales became longer.

Older repository pages call the original design **Version 1** and the corrected design **Version 2**. Conversation design numbers were different; use the capacitor values to identify each circuit. “Corrected” means the capacitor revision. The bulk-grounding check is a separate circuit change.

## Read in this order

1. [Complete original/corrected comparison and evidence status](comparison.md).
2. [Why the coupling capacitor values changed](capacitor-revision.md).
3. [New notebook collections: original transient analysis and capacitor correction](notes/additional-collections.md).
4. [Earlier handwritten pages 01–38, including corrected-design work on pages 23–38](notes/README.md).
5. [Earlier simulation evidence](results/evidence.md) and [additional current, frequency and bulk-check screenshots](results/additional-evidence.md).
6. [Historical LTspice schematics and simulation instructions](simulations/README.md).
7. [Earlier sizing and square-law analysis](design-calculations.md), retained as a separately labelled model.

## Current numerical comparison

For a 2 mV peak, 1 kHz cosine input, the shared gm/ro hand model gives:

| Peak AC quantity | Original | Corrected |
|---|---:|---:|
| Output voltage | 19.541 mV | 19.731 mV |
| MOS drain current | 15.991 µA | 16.068 µA |
| Output/load current | 1.954 µA | 1.973 µA |
| Source-capacitor current | 15.982 µA | 16.060 µA |
| Gate time constant | 1.594 ms | 7.938 ms |

These are **hand-model results**, not new LTspice runs. The historical screenshots show about 457.264 µA DC drain current and about 0.835 mW total supply power. The output signal is in millivolts; current plots with a DC offset must not be read as AC amplitude alone.

[Full amplitudes, phases and RC estimates](results/shared-hand-model.md) · [CSV table](results/shared-hand-model.csv).

## Reproduce the calculations

The current comparison uses the same notebook gm and ro for both capacitor sets:

```bash
python scripts/compare_designs.py --write
```

The earlier square-law analysis uses a different parameter set (gm ≈ 7.865 mS, ro ≈ 42.74 kΩ). It remains available for historical comparison:

```bash
python -m pip install -r requirements.txt
python scripts/analyze.py
```

[Earlier analytical output](results/analytical-values.txt). Do not treat the parameter difference between these two scripts as a difference between the two capacitor designs.

## Evidence status

The November assembly adds **30 notebook photographs and 35 simulation images (30 screenshots plus five screen photographs)**, with [original filenames and checksums](results/source-manifest.csv). Original image bytes and earlier material are preserved.

Corrected-design calculations and DC/AC/transient evidence are present. [Five corrected-capacitor transient screen photographs](results/additional-evidence.md#corrected-capacitor-transient-screen-photographs) show the gate, source/RS, CS current, RD current and output/CD current. Exact startup reconciliation, extracted BSIM small-signal parameters and same-run half-power crossings remain open. The separate bulk-grounded DC screenshots for both capacitor designs show approximately 335.991 µA; they are indexed separately from the approximately 457.264 µA historical comparison. No new LTspice simulation was run during this assembly.
