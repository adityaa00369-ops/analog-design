# Correcting the lower cutoff: Draft14 to Draft6

The target was a lower cutoff near **100 Hz**. Draft14 gave a lower edge around **200 Hz** in the supplied LTspice plots. The correction increased the input and output coupling capacitors; Draft6's plot then showed a lower edge near **100 Hz**.

## What changed

| Component | Draft14: original | Draft6: corrected |
|---|---:|---:|
| Input coupling CG | 24.7 nF | 123 nF |
| Output coupling CD | 140.1 nF | 1 µF |
| Source bypass CS | 22.10 µF | 22.10 µF |
| Supply, resistors and NMOS W/L | Unchanged | Unchanged |

[Original correction notebook](notes/additional-collections.md#why-the-capacitors-were-corrected) · [Corrected circuit drawing](notes/capacitor-correction/IMG_20261129_145652.jpg)

## Why the first values missed the target

For the input network, the gate divider appears as

$$R_G=182\ \mathrm{k}\Omega\parallel100\ \mathrm{k}\Omega
\approx64.54\ \mathrm{k}\Omega.$$

Setting its individual corner to 100 Hz gives

$$C_G=\frac{1}{2\pi R_G(100\ \mathrm{Hz})}\approx24.7\ \mathrm{nF}.$$

For the output coupling estimate, assume the source is at AC ground. The capacitor sees approximately

$$R_{eq,D}=(R_D\parallel r_o)+R_L\approx11.35\ \mathrm{k}\Omega.$$

This gives CD ≈ 140 nF for another individual corner near 100 Hz.

At its own corner, each simple high-pass network passes only 0.707 of the signal amplitude. Two independent such sections would together pass 0.5, or −6 dB. The source-bypass network also affects this amplifier. **An individual capacitor's corner is therefore not the whole amplifier's lower cutoff.**

The notebook's three-section example illustrates accumulated attenuation. The source-bypass network has a pole and a zero, so that example is not the exact response of this circuit.

## How the revised values were chosen

The correction notes choose a lower individual coupling corner of about 20 Hz, leaving much less coupling loss at the 100 Hz target.

$$C_G=\frac{1}{2\pi(64.54\ \mathrm{k}\Omega)(20\ \mathrm{Hz})}
\approx123.3\ \mathrm{nF}.$$

The selected value is **123 nF**.

The same isolated estimate gives **CD ≈ 0.701 µF** for 20 Hz. The selected value is **1 µF**, giving an isolated corner of about 14 Hz. **CS stays at 22.10 µF.**

[CG calculation](notes/capacitor-correction/IMG_20261111_230031.jpg) · [CD calculation and selection](notes/capacitor-correction/IMG_20261111_230053.jpg)

## What the simulations show

| Supplied plot | Cursor frequency | Cursor gain |
|---|---:|---:|
| [Draft14](results/screenshots/draft14/04-ac-low-frequency.png) | 190.694 Hz | 16.356329 dB |
| [Draft6](results/screenshots/draft6/05-ac-revised.png) | 101.83585 Hz | 16.472597 dB |

These are plotted points near the lower edge and support the approximate **200 Hz → 100 Hz** improvement. An exact −3 dB crossing is measured relative to the midband gain of the same run.

## Effect on DC, gain and settling

Changing only the coupling capacitors leaves the ideal steady DC bias unchanged. At 1 kHz, both versions already pass most of the signal, so their gains are close. The improvement is most noticeable near the low-frequency edge.

Larger capacitors also increase the associated RC time scales:

| Estimate | Draft14 | Draft6 |
|---|---:|---:|
| Gate τ = RG × CG | 1.594 ms | 7.938 ms |
| Isolated output τ = Req,D × CD | 1.590 ms | 11.348 ms |

The output estimate assumes the source is at AC ground; the full circuit can have several startup decay terms. Both designs have handwritten transient calculations and simulation images in the [comparison](comparison.md).
