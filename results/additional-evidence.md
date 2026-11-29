# Additional simulation evidence

Full original screenshots are preserved. **A transient cursor is an instantaneous value, not automatically a peak amplitude, RMS value or DC average.** Signs follow LTspice element reference directions. Different cursor times cannot be used for an instantaneous KCL sum.

See [the main evidence index](evidence.md) for the earlier DC, AC and node-voltage captures.

| Design/case | Trace or purpose | Cursor x | Cursor y | Full image |
|---|---|---|---|---|
| Original | Drain V(n003), initial DC level | 0 s | 1.1598307 V | [Open](screenshots/original-currents/01-drain-initial.png) |
| Original | I(RD), later cursor | 25 ms | 470.72502 µA | [Open](screenshots/original-currents/02-rd-later.png) |
| Original | I(RD), initial current | 0 s | 457.26378 µA | [Open](screenshots/original-currents/03-rd-initial.png) |
| Original | I(CD), later cursor | 24.972437 ms | 1.8674126 µA | [Open](screenshots/original-currents/04-cd-later.png) |
| Original | Source V(n008), later cursor | 25.222469 ms | 99.796765 mV | [Open](screenshots/original-currents/05-source-later.png) |
| Original | I(RS), later cursor | 25.221976 ms | 457.78359 µA | [Open](screenshots/original-currents/06-rs-later.png) |
| Original | I(RS), initial current | 0 s | 457.26378 µA | [Open](screenshots/original-currents/07-rs-initial.png) |
| Original | I(CS), later cursor | 24.986256 ms | 15.316838 µA | [Open](screenshots/original-currents/08-cs-later.png) |
| Original | Id(CMOSN1), early cursor | 165.56291 µs | 449.87526 µA | [Open](screenshots/original-currents/09-mos-drain-early.png) |
| Original | Id(CMOSN1), later cursor | 8.995585 ms | 472.75693 µA | [Open](screenshots/original-currents/10-mos-drain-later.png) |
| Original | I(RD), initial cursor; use image for exact value | — | See image | [Open](screenshots/original-currents/11-rd-initial-wide.png) |
| Original | I(CD), initial current approximately zero | 0 s | ≈ 0 A | [Open](screenshots/original-currents/12-cd-initial.png) |
| Original | I(CD), positive cursor | 13.977901 ms | 1.8795481 µA | [Open](screenshots/original-currents/13-cd-peak.png) |
| Original | I(R5), positive cursor | 15.469613 ms | 1.8692098 µA | [Open](screenshots/original-currents/14-load-peak.png) |
| Original | I(RS), DC level plus small ripple | 50.166852 ms | 457.75097 µA | [Open](screenshots/original-currents/15-rs-ripple.png) |
| Original | I(CS), later cursor | 48.980716 ms | 15.371696 µA | [Open](screenshots/original-currents/16-cs-current.png) |
| Original | Gate initial voltage | 0 s | 638.29786 mV | [Open](screenshots/original-currents/17-gate-initial.png) |
| Original | Gate waveform near 5τ; 24.7 nF schematic, not corrected 123 nF | — | See image | [Open](screenshots/original-currents/18-gate-settling.png) |
| Original | Original-capacitor schematic in Draft6 window | — | See image | [Open](screenshots/original-april/schematic.png) |
| Original | Original-capacitor operating point | — | See image | [Open](screenshots/original-april/op.png) |
| Original | Original-capacitor low-frequency AC cursor | — | See image | [Open](screenshots/original-april/ac.png) |
| Original | Original-capacitor drain resistor transient | — | See image | [Open](screenshots/original-april/rd-transient.png) |
| Original | Original-capacitor drain voltage transient | — | See image | [Open](screenshots/original-april/drain-transient.png) |
| Original | Far high-frequency cursor, not half-power crossing | 28.440196 GHz | 7.5794623 dB | [Open](screenshots/high-frequency/original-far-cursor.png) |
| Original | High-frequency cursor near half-power level | 1.9696181 GHz | 16.565821 dB | [Open](screenshots/high-frequency/original-near-crossing.png) |
| Corrected | High-frequency cursor near half-power level | 1.9342689 GHz | 16.640174 dB | [Open](screenshots/high-frequency/corrected-near-crossing.png) |
| Corrected | Far high-frequency cursor, not half-power crossing | 48.461099 GHz | 7.3998465 dB | [Open](screenshots/high-frequency/corrected-far-cursor.png) |
| Bulk-grounded check | Corrected capacitors with different bulk connection; separate bias case | — | See image | [Open](screenshots/bulk-check/corrected-op.png) |
| Bulk-grounded check (original capacitors) | Original capacitors with bulk grounded; same DC result as corrected-capacitor bulk-grounded check | — | See image | [Open](screenshots/bulk-check/original-op.png) |
| Historical sizing | Earlier sizing Python output; not current common-parameter AC result | — | See image | [Open](screenshots/historical-sizing/python-output.png) |

## Corrected-capacitor transient screen photographs

These five photographs show LTspice running the corrected capacitors: CG = 123 nF, CD = 1 µF, CS = 22.10 µF. They are simulation evidence, not notebook pages. Their earlier supplementary-file paths are retained.

| Photo | Trace | Cursor time | Cursor value |
|---|---|---:|---:|
| [S01](../notes/supplementary-pages/01.jpg) | Gate V(n006) | 50 ms | 640.28822 mV |
| [S02](../notes/supplementary-pages/02.jpg) | Source V(n008) and I(RS); current cursor selected | 50.278707 ms | 457.74324 µA |
| [S03](../notes/supplementary-pages/03.jpg) | I(CS) | 49.972452 ms | 15.576913 µA |
| [S04](../notes/supplementary-pages/04.jpg) | I(RD) | 18 ms | 470.51317 µA |
| [S05](../notes/supplementary-pages/05.jpg) | Output V(n004) and I(CD) | 0–36 ms displayed | No numerical cursor |

The output and CD-current traces use opposite signs in S05; preserve the probe reference direction when comparing signed quantities. Perspective in a screen photograph must not be interpreted as amplitude drift. These images support a direct original/corrected comparison, while exact peak extraction and full startup fitting still require raw waveforms or suitable cursor measurements.

## Interpretation limits

- The November current plots show the **original capacitors**, even when a filename or window title is reused.
- I(CD) and I(R5) are currents in the same series branch; their magnitudes agree at the same instant, with sign depending on element reference direction. The displayed cursors occur at different times.
- The I(RS) waveform shows a small AC ripple on the approximately 457 µA DC current. Most, rather than literally all, of the 1 kHz source AC current passes through CS.
- The two high-frequency cursors near 1.93–1.97 GHz are historical simulation evidence. Exact fH requires the half-power level from the same run; these are not measurements of transistor fT or hardware bandwidth.
- The bulk-grounded screenshots are a separate check: approximately 335.991 µA, VS ≈ 73.246 mV and VD ≈ 1.32961 V. They must not be mixed with the historical approximately 457.264 µA capacitor comparison.
- Corrected-design handwritten transient calculations and five matching simulation screen photographs are both present. Identify this set by CG = 123 nF and CD = 1 µF, not by the reused Draft6 window title.
