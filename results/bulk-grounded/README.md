# Bulk-grounded amplifier: reproducible validation

Checked on 1 December 2026 using **ngspice 44.2**, the supplied T58F BSIM3v3.1 card, and the [new explicitly bulk-grounded circuits](../../simulations/README.md). These are new simulations, not new LTspice screenshots. The historical floating-bulk files and all original images are preserved.

**Result:** grounding the bulk changes the bias. Both capacitor sets now give ID = 335.990687 µA and approximately 16.32 dB gain. Changing the coupling capacitors improves the lower cutoff but does not restore the historical approximately 20 dB gain. This is a reproducible learning project with a documented gain shortfall, not a claim that every original target has been met.

## Circuit and model assumptions

- VDD = 1.8 V; RG1/RG2 = 182 kΩ/100 kΩ; RD/RS/RL = 1.4 kΩ/218 Ω/10 kΩ.
- NMOS W/L = 93.6 µm/0.36 µm. The author identifies the process as TSMC 180 nm; a 0.36 µm channel length is the chosen device dimension.
- CG/CD = 24.7 nF/140.1 nF (Original), or 123 nF/1 µF (Corrected); CS = 22.10 µF in both.
- Bulk explicitly connects to ground, **not to the source**. Temperature is 27 °C.
- NRD = NRS = 0 explicitly disables external sheet-resistance contributions for this idealized circuit. The model's internal RDSW parameter is unchanged. AD = AS = PD = PS = 0 are explicit schematic-level inputs; this is not layout-extracted geometry.
- Input source resistance is zero, load is an ideal 10 kΩ, and no external wiring/probe capacitance is added.
- The supplied [model card](../../simulations/tsmc081.lib) includes NMOS and PMOS numerical parameters unchanged. Only the NMOS is exercised here. Its own comment says the flicker-noise parameters came from another process; no noise claim is made.

The zero-squares choice matters: leaving ngspice's NRD/NRS at 1 gave ID ≈ 329.927 µA in the preliminary check. With explicit zeros, ID, VG, VS and VD agree with the uploaded [original](../screenshots/bulk-check/original-op.png) and [corrected](../screenshots/bulk-check/corrected-op.png) bulk-grounded DC screenshots to their displayed precision. This agreement does not prove every simulator setting is identical. The new deck makes its assumptions explicit instead of relying on defaults.

## Operating point: identical for both capacitor sets

| Quantity | New ngspice result |
|---|---:|
| VG | 0.638297872 V |
| VS | 0.073245969 V |
| VD | 1.329613036 V |
| VGS / VDS | 0.565051903 V / 1.256367067 V |
| MOS drain current | 335.990687 µA |
| Total supply current, including divider | 342.373667 µA |
| Supply power | 0.616273 mW |
| gm | 5.675398 mS |
| gds | 52.231595 µS |
| ro = 1/gds | 19.145500 kΩ |
| gmb | 1.510806 mS |
| Model-reported VTH / VDSAT | 0.481583012 V / 0.085430768 V |

These extracted values apply to the **new bulk-grounded bias**. The notebook comparison still uses the same gm = 8.340 mS and ro = 36 kΩ in both of its capacitor sets. Neither parameter set is a capacitor-dependent change.

## Frequency response and targets

![New bulk-grounded frequency response](bode.svg)

AC source magnitude is 1 V; gain is V(out)/V(in). Sweep: 300 points per decade, 1 Hz to 10 GHz. Each half-power level is the maximum gain in that same sweep minus 10 log10(2) = 3.010300 dB. Crossings use interpolation in log frequency; the digits below describe numerical results, not measurement accuracy.

| Quantity | Original | Corrected |
|---|---:|---:|
| Midband/peak gain | 16.32408 dB | 16.32432 dB |
| Lower half-power crossing | 180.46 Hz | 76.63 Hz |
| Gain at 100 Hz | 8.50300 dB | 14.28088 dB |
| Loss at 100 Hz relative to peak | 7.82108 dB | 2.04344 dB |
| Gain at 1 kHz | 16.21264 dB | 16.29728 dB |
| Gain at 100 kHz | 16.32407 dB | 16.32432 dB |
| Exploratory model upper half-power crossing | 1.39304 GHz | 1.39301 GHz |

| Original design goal | Result for corrected capacitors with grounded bulk |
|---|---|
| Approximately 20 dB gain | **Not met:** 16.32 dB; a further bias/device/resistor design change would be needed |
| Lower cutoff near 100 Hz | 76.63 Hz; 100 Hz is within the half-power passband, but is not the −3 dB point |
| Operation through 100 kHz | Supported by this idealized small-signal model |
| Supply power below 1 mW | Met in this nominal simulation: 0.6163 mW |

The GHz crossing is an exploratory result of this schematic model, **not transistor fT or a hardware bandwidth guarantee**. Layout junction geometry, interconnect, source impedance and probe loading are absent. No process-corner or temperature sweep is claimed.

## Time-domain comparison

![Startup and late-time output](transient.svg)

The source is a 2 mV peak, 1 kHz cosine. A normal operating-point initialization is used; no UIC, zero-capacitor startup or supply ramp is requested. The transient log starts with input = +2 mV, gate at its bias voltage and output = 0 V. The input capacitor therefore initially holds gate-bias minus 2 mV. The 0–100 ms simulation uses a maximum step of 2 µs. Fits use 80–100 ms and include a DC term; they do not assume a single cursor is the peak.

| Peak fundamental quantity at 1 kHz | Original | Corrected |
|---|---:|---:|
| Output from AC analysis | 12.931894 mV | 13.058527 mV |
| Output from transient fit | 12.930888 mV | 13.057497 mV |
| Transient output phase relative to cosine | −165.764224° | −175.248617° |
| MOS drain-current AC component | 10.581587 µA | 10.633572 µA |
| CS current | 10.575818 µA | 10.627775 µA |
| CD/load current | 1.293089 µA | 1.305750 µA |
| RS AC component = vs/218 Ω | 0.349365 µA | 0.351078 µA |

Most source AC current goes through CS, but RS still carries a small AC ripple as well as DC. Currents with different phases must be added as phasors, not by adding their peak magnitudes. Positive capacitor-current directions in these decks are input→gate, drain→output, and source→ground.

The fitted output amplitude differs from the AC prediction by −0.0078% and −0.0079%; phase differences are below 0.001°. A [second run with a 1 µs maximum step](time-step-check.csv) changed fitted output amplitudes by about 0.0012%. Finite signal size, interpolation and integration contribute to the residual differences. The corrected output still has a fitted mean of approximately −3.38 µV over 80–100 ms; it is not asserted to be exactly settled.

## Hand analysis at the same new bias

For a grounded bulk, the low-frequency drain-current equation includes body effect:

$$\widetilde i_d=\frac{g_m\widetilde v_g}{1+(g_m+g_{mb})Z_S+g_{ds}(Z_D+Z_S)}.$$

Here $Z_S=R_S\parallel1/(sC_S)$ and $Z_D=R_D\parallel(R_L+1/(sC_D))$. Use $v_d=-i_dZ_D$, followed by $i_L=v_d/(R_L+1/(sC_D))$ and $v_o=i_LR_L$. There is no circular derivation. This approximation omits internal MOS capacitances; the BSIM simulation includes them.

With the extracted parameters, the calculated 1 kHz output is 12.932335 mV / 13.058618 mV, within 0.004% of the BSIM AC result. The [startup calculation](../../scripts/startup_model.py) solves the three-capacitor linear network, rather than assigning one exponential to every node:

$$v_o(t)=\Re\{\widetilde V_o e^{j\omega t}\}+\sum_{k=1}^{3}A_ke^{p_kt}.$$

| Linear-network time constants, extracted bias | Original | Corrected |
|---|---:|---:|
| Fastest | 1.55270 ms | 1.93842 ms |
| Middle | 1.59411 ms | 7.93830 ms |
| Slowest | 1.98920 ms | 11.37314 ms |
| Full 0–100 ms output difference from nonlinear BSIM: RMS | 0.05152 mV | 0.05659 mV |
| Full 0–100 ms output difference from nonlinear BSIM: maximum | 0.31655 mV | 0.43146 mV |

The startup approximation is therefore useful but not exact. Pole/coefficient values and errors are in [summary.json](summary.json). Closely spaced poles can have large individual coefficients which cancel; those coefficients are not individual measured voltage peaks.

For the **separate notebook gm/ro model**, [shared-startup.json](../shared-startup.json) gives lower cutoffs 186.000 Hz / 86.325 Hz and slowest time constants 1.79001 ms / 11.38704 ms. These analytical results must not be substituted for either historical screenshot cutoffs or the new grounded-bulk simulation.

## Reproduce and inspect

Install ngspice and the Python dependencies, then run from the repository root:

```bash
python -m pip install -r requirements.txt
python scripts/run_spice.py
python scripts/startup_model.py
python scripts/compare_designs.py --write
```

Use `--ngspice /path/to/ngspice` if it is not on PATH. An independent convergence run can use `--max-step-us 1 --output /tmp/analog-refined`.

- [Original AC CSV](original-ac.csv) / [Corrected AC CSV](corrected-ac.csv): complex node phasors and gain.
- [Original transient CSV](original-transient.csv) / [Corrected transient CSV](corrected-transient.csv): SI units, exported every 20 µs from a simulation whose maximum step was 2 µs. Fits use the finer internal data before export.
- [Original simulator log](original-ngspice.txt) / [Corrected simulator log](corrected-ngspice.txt), [simulator version](simulator-version.txt), [Python package versions](python-versions.txt), [input checksums](input-sha256.csv), [complete numerical results](summary.json).

The script checks identical DC operating points across capacitor cases, DC KCL including divider current, AC versus transient amplitude/phase, and the independent low-frequency equation. It also verifies the linear startup solution's zero initial output.

Warnings are retained: ngspice ignores XL/XW for this model implementation; the historical LTspice log also reported ignored XL/XW. The model raises PD/PS from zero to W internally and reports that adjustment. These declared parasitic assumptions limit high-frequency interpretation. The local installation also reported a missing global `spinit` file; the deck supplies its model and analysis settings explicitly.

The model implementation/version support is documented in the [official ngspice manual](https://ngspice.sourceforge.io/docs/ngspice-44-manual.pdf), section 7.6.3.3. This run selected BSIM3v3.1, as shown in the saved logs.

**Remaining checks:** run the new decks in LTspice to compare the two simulators; specify real layout/source/load parasitics before making physical bandwidth claims; redesign and rerun if 20 dB is a firm requirement. The old handwritten arithmetic remains visible in the original images; the typed equations and clearly labelled numerical cases are the checked reference.
