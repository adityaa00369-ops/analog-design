# 1.8 V common-source NMOS amplifier

An analog-design learning project by Aditya: hand calculations, capacitor selection, LTspice evidence, and reproducible BSIM3 simulations. The study follows the input signal through the gate, transistor, source bypass and output load, including DC bias, AC currents, phase and startup.

**Start with the [checked bulk-grounded results](results/bulk-grounded/README.md).** They include the supplied model, runnable circuits, extracted small-signal parameters, AC and transient data, and explicit limitations. The [historical comparison](comparison.md) preserves the earlier calculations and screenshots.

## What the verification found

The archived LTspice schematics had a floating bulk terminal. New circuits explicitly ground it. This changes the operating point, so the historical approximately 20 dB results cannot be reused for the new circuit.

| Nominal simulation, ngspice 44.2 at 27 °C | Original capacitors | Corrected capacitors |
|---|---:|---:|
| CG / CD | 24.7 nF / 140.1 nF | 123 nF / 1 µF |
| CS | 22.10 µF | 22.10 µF |
| DC drain current | 335.991 µA | 335.991 µA |
| Midband gain | 16.324 dB | 16.324 dB |
| Lower half-power frequency | 180.46 Hz | 76.63 Hz |
| Output at 1 kHz, 2 mV peak input | 12.932 mV peak | 13.059 mV peak |
| Total DC supply power | 0.6163 mW | 0.6163 mW |

The new DC results match the uploaded bulk-grounded DC screenshots to their displayed precision. The AC output amplitude and a late-time transient fit agree within 0.01%. [Settings, warnings, equations and checks](results/bulk-grounded/README.md).

**Target status:** the capacitor revision improves low-frequency transmission and the nominal power is below 1 mW. The original approximately 20 dB gain target is **not met after grounding the bulk**. Reaching it needs another design iteration. The simulation supports operation through 100 kHz under the stated ideal-source/load assumptions; it is not hardware or layout validation.

![Bulk-grounded circuit](simulations/bulk-grounded.svg)

![Original and corrected capacitor response](results/bulk-grounded/bode.svg)

## Keep the three kinds of evidence separate

| Case | Meaning |
|---|---|
| Historical LTspice screenshots and original ASCs | Original record; floating-bulk ASCs, approximately 457.264 µA historical bias. Separate later bulk-grounded DC screenshots also exist. |
| Shared notebook hand model | Same **gm = 8.340 mS and ro = 36 kΩ for both capacitor sets**; omits body effect and internal MOS capacitances. |
| New bulk-grounded BSIM3 runs | Explicit bulk and parasitic assumptions; extracted gm = 5.675398 mS, ro = 19.145500 kΩ and gmb = 1.510806 mS, identical for both capacitor sets. |

“Corrected” means the coupling-capacitor revision. Bulk grounding is a separate change. The new extracted values do not replace the notebook values in the historical hand comparison. Older version numbers were used inconsistently in conversation; identify a design by its capacitor values.

The supplied T58F BSIM3v3.1 model is identified by the author as TSMC 180 nm. Both NMOS and PMOS cards are included unchanged numerically. Its flicker-noise coefficients were copied from another process according to the original comments; noise is not validated here.

## Reproduce

Install ngspice and Python, then run:

```bash
python -m pip install -r requirements.txt
python scripts/run_spice.py
python scripts/compare_designs.py --write
python scripts/startup_model.py
```

The first command after installation regenerates the **new BSIM3 results**. The next two regenerate the **shared notebook-model comparison and three-pole startup calculation**. [Simulation instructions and LTspice circuit files](simulations/README.md).

LTspice has not been rerun for the new circuits here. The new ngspice results are clearly labelled and a cross-simulator check remains useful. No process-corner, temperature, layout or noise validation is claimed.

## Explore the work

1. [New bulk-grounded validation: targets, data, plots and limitations](results/bulk-grounded/README.md).
2. [Original/corrected historical comparison](comparison.md) and [why the capacitors changed](capacitor-revision.md).
3. [Checked corrections to the handwritten approximations](results/technical-corrections.md).
4. [Earlier handwritten pages 01–38](notes/README.md), including corrected-design work on pages 23–38, and [additional notebook collections](notes/additional-collections.md).
5. [Earlier simulation evidence](results/evidence.md), [additional screenshots](results/additional-evidence.md) and [source-image manifest](results/source-manifest.csv).
6. [Earlier square-law sizing analysis](design-calculations.md), retained as a separate historical model.

The November collection contains **30 added notebook photographs and 35 simulation images**, including five corrected-capacitor transient screen photographs. All 65 image files and the earlier material are preserved. Original handwritten mistakes remain visible as part of the design history; the typed corrections identify which equations and results to use.
