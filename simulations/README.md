# Simulation files and reproduction

## Start with the explicit bulk-grounded circuits

| Capacitor set | Portable SPICE deck | LTspice schematic |
|---|---|---|
| Original: CG = 24.7 nF, CD = 140.1 nF | [original-bulk-grounded.cir](original-bulk-grounded.cir) | [original-bulk-grounded.asc](original-bulk-grounded.asc) |
| Corrected: CG = 123 nF, CD = 1 µF | [corrected-bulk-grounded.cir](corrected-bulk-grounded.cir) | [corrected-bulk-grounded.asc](corrected-bulk-grounded.asc) |

Both use [common-source.inc](common-source.inc), or its equivalent schematic topology, and the supplied [tsmc081.lib](tsmc081.lib). Keep these files together in this directory. The new NMOS bulk is explicitly grounded. NRD/NRS = 0 and AD/AS/PD/PS = 0 are explicit schematic-level assumptions, not layout extraction. The model parameters have not been tuned.

[Complete results and limitations](../results/bulk-grounded/README.md) · [Circuit drawing](bulk-grounded.svg).

### ngspice reproduction

Install ngspice and the Python requirements, then from the repository root:

```bash
python -m pip install -r requirements.txt
python scripts/run_spice.py
```

The script runs operating point, AC and transient analysis, exports CSV/JSON/logs, produces plots, and checks DC KCL and AC/transient agreement. Use `--ngspice /path/to/ngspice` for a non-PATH installation. It was run with ngspice 44.2. The `VERSION=3.1` model implementation is shown in the saved logs.

### LTspice reproduction

Open either new ASC. Transient is enabled: 100 ms duration, 2 µs maximum step, 2 mV peak 1 kHz cosine. Use node labels `in`, `g`, `d`, `s` and `out` for probes. For DC or AC, disable the transient directive and enable the supplied `.op` or `.ac` directive. Keep only the desired analysis enabled. Use 27 °C and the stated tolerances. The portable CIR files are also available as netlists.

The new ASCs were checked for connectivity and agreement with the CIR topology, but **were not run in LTspice here**. Compare the new LTspice results with the labelled ngspice results rather than treating the older screenshots as new reruns. For AC cutoff measurements, use the gain from that same run and subtract 3.010300 dB. The 10 GHz sweep endpoint is only for exploring this idealized model's response; it is not a verified physical bandwidth specification.

The normal operating-point transient starts with the cosine at +2 mV and the capacitors initialized by the simulator. Do not add `uic`, `startup`, a supply ramp or arbitrary capacitor initial conditions when comparing the saved startup waveform.

## Supplied model and warnings

The author supplied the complete T58F NMOS/PMOS BSIM3v3.1 card, identified as TSMC 180 nm. It is now committed as `tsmc081.lib`; no separate model download or copy from chat is required. The chosen transistor length is 0.36 µm. Only the NMOS is validated in this amplifier study.

Original comments are retained, including the note that flicker-noise parameters came from another process. Noise is unvalidated. Both the historical LTspice log and the new ngspice run report ignored XL/XW parameters. The new log also records the model's PD/PS adjustment from zero to W. See the result report for these limitations and the explicit external diffusion-resistance assumption.

## Historical circuits: preserved, not the recommended starting files

| Capacitor set | Portable historical schematic | Unchanged supplied files |
|---|---|---|
| Original | [Draft14](draft14-historical.asc) | [Original ASC](historical-originals/Draft14.asc), [original log](historical-originals/Draft14.log) |
| Corrected | [Draft6](draft6-historical.asc) | [Original ASC](historical-originals/Draft6.asc) |

Draft6 uses `nmos4` at (112,96): the bulk pin is (160,144), its wire ends at (160,176), and the source is at (160,192). The 16-unit gap leaves the bulk floating. The historical Draft14 log also reports a floating node. These archived files remain unchanged to preserve the record; running them is not equivalent to running the new bulk-grounded circuits.

The portable historical copies already use the local model path. Draft6's portable copy uses ASCII `u` for micro. The original ASCs retain their supplied encoding and absolute paths.

Separate bulk-grounded DC screenshots exist for [original capacitors](../results/screenshots/bulk-check/original-op.png) and [corrected capacitors](../results/screenshots/bulk-check/corrected-op.png), showing ID ≈ 335.991 µA. The historical approximately 457.264 µA plots belong to the earlier wiring case. Do not mix those DC offsets or their small-signal parameters.
