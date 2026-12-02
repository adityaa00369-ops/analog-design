# LTspice files for Draft14 and Draft6

| Design | Portable copy | Original files |
|---|---|---|
| Draft14: original capacitors | [draft14-historical.asc](draft14-historical.asc) | [Draft14.asc](historical-originals/Draft14.asc), [recorded log](historical-originals/Draft14.log) |
| Draft6: corrected capacitors | [draft6-historical.asc](draft6-historical.asc) | [Draft6.asc](historical-originals/Draft6.asc) |

Draft14 uses CG = 24.7 nF and CD = 140.1 nF. Draft6 uses CG = 123 nF and CD = 1 µF. Both use CS = 22.10 µF.

## Model and files

The supplied [tsmc081.lib](tsmc081.lib) contains the T58F CMOSN/CMOSP BSIM3 v3.1 Level 49 model card, identified by the author as the TSMC 180 nm model. Its parameter values and comments are preserved. The card notes that its flicker-noise parameters came from another process; this project reports DC, AC and transient work, not a noise study.

The portable copies use the local model filename instead of the original computer's absolute path and write the micro prefix as 'u'. The circuit values and original connections are preserved.

## Open in LTspice

1. Download the repository so each portable ASC stays beside 'tsmc081.lib'.
2. Open the required schematic and enable the analysis directive: '.op', '.ac' or '.tran'.
3. For DC, compare the operating point. For AC, compare output/input gain and use the same run's midband gain to locate the −3 dB level. For transient, compare early settling and the later repeating waveform.

The supplied transient test is a 2 mV peak, 1 kHz cosine input. Changing which analysis is enabled does not change the design.

## Note about the archived wiring

The original four-terminal NMOS bulk wiring includes an unconnected terminal; the Draft14 log also records a floating-node warning. The archive preserves that wiring and the supplied screenshots, so the comparison describes the recorded simulations. Changing the bulk connection changes the bias and requires new results; it is not part of the coupling-capacitor revision.

[DC, AC and transient screenshots](../results/evidence.md) · [Draft14/Draft6 comparison](../comparison.md)
