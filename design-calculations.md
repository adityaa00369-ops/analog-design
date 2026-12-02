# From specifications to the NMOS amplifier

This page follows the author's design work for **Draft14 and Draft6**. The original handwritten pages and Python-output screenshot are linked beside the relevant steps.

## 1. Choose the circuit and specifications

The circuit is a common-source NMOS amplifier with a gate-divider bias, drain resistor, source resistor and bypass capacitor, and input/output coupling capacitors.

The targets were a 1.8 V supply, about 20 dB gain, a lower cutoff near 100 Hz, operation through 100 kHz, a 1 mW power budget and a 10 kΩ load. The transient test uses a 2 mV peak, 1 kHz signal.

[Original specification page](notes/original-pages/10-155036.jpg) · [Circuit and small-signal notes](notes/README.md#circuit-and-small-signal-foundations)

## 2. Use gm/ID and Python to estimate transistor size

The supplied **TSMC 180 nm model** is a CMOSN BSIM3 v3.1, Level 49 card. The sizing work uses its oxide-thickness and mobility parameters with simplified device equations:

| Input or choice | Value |
|---|---:|
| Oxide thickness | 4.1 nm |
| Low-field mobility U0 | 273.8094 cm²/(V·s) |
| Calculated oxide capacitance per area | About 8.422 mF/m² |
| Calculated μnCox | About 230.6 µA/V² |
| Chosen channel length L | 0.36 µm |
| Chosen gm/ID | 15 V⁻¹ |
| Hand-model λ estimate | 0.05 V⁻¹ |

The initial current estimate is

$$I_D \approx \frac{1\ \mathrm{mW}}{1.8\ \mathrm V} \approx 556\ \mu\mathrm A.$$

With the selected gm/ID:

$$g_m=(g_m/I_D)I_D \approx 15(556\ \mu\mathrm A)=8.340\ \mathrm{mS}.$$

The hand model gives

$$V_{OV}\approx\frac{2}{g_m/I_D}=0.1333\ \mathrm V,\qquad
r_o\approx\frac{1}{\lambda I_D}\approx36\ \mathrm{k}\Omega.$$

Using the saturation-current approximation and the original VDS target of 0.9 V:

$$\frac WL\approx
\frac{2I_D}{\mu_n C_{ox}V_{OV}^{2}(1+\lambda V_{DS})}
\approx260,\qquad W\approx93.6\ \mu\mathrm m.$$

The earlier Python output shows W ≈ 97.6 µm; the handwritten calculation includes the channel-length-modulation factor and obtains the 93.6 µm used in the schematics. These are stages in the sizing work, not different sizes assigned to Draft14 and Draft6.

The Python screenshot also records a **transit-frequency estimate** using gate capacitance. Its 4.78 GHz value uses a Cgs-only approximation; it is not a measured transistor fT or the amplifier's upper cutoff. The original Python output is preserved as a screenshot; the original sizing source file is not included in the supplied files.

[Python sizing output](results/screenshots/historical-sizing/python-output.png) · [gm and ro calculation](notes/original-pages/13-155118.jpg) · [Width derivation](notes/original-pages/15-width.jpg) · [Supplied model](simulations/tsmc081.lib)

## 3. Calculate and select the resistors

With the source approximately at AC ground, the midband estimate is

$$A_v\approx-g_m(R_D\parallel R_L\parallel r_o).$$

A gain magnitude of 10 requires an effective load of about 10/0.00834 = 1.20 kΩ. Including the 10 kΩ load and 36 kΩ output resistance gives RD ≈ 1.42 kΩ; the selected value is **1.4 kΩ**.

Using the initial ID and VDS targets:

$$R_S\approx\frac{V_{DD}-V_{DS}}{I_D}-R_D
\approx219\ \Omega.$$

The selected source resistor is **218 Ω**. The installed gate divider is **182 kΩ / 100 kΩ**, giving

$$V_G=1.8\frac{100}{182+100}\approx0.6383\ \mathrm V.$$

Early threshold and gate-voltage estimates in the notebook are approximate. The installed divider and the simulated operating point determine the final bias.

[Drain resistor](notes/original-pages/16-155125.jpg) · [Source resistor](notes/original-pages/17-155134.jpg) · [Gate divider](notes/original-pages/18-155140.jpg)

## 4. Check DC bias and power

The supplied operating-point screenshots record approximately:

| Quantity | Recorded value |
|---|---:|
| Drain current | 457.264 µA |
| Gate voltage | 0.638298 V |
| Source voltage | 0.099684 V |
| Drain voltage | 1.15983 V |

The divider takes 1.8 V / 282 kΩ ≈ 6.383 µA. Total DC supply power is therefore

$$P_{DC}\approx1.8(457.264+6.383)\ \mu\mathrm A
\approx0.835\ \mathrm{mW}.$$

The initial 556 µA sizing target counts only the transistor branch. Including the divider is necessary when checking the total 1 mW budget. Design estimates such as gm = 8.340 mS and ro = 36 kΩ are kept distinct from quantities read from the operating-point screenshots.

[Draft14 DC screenshot](results/screenshots/draft14/02-op-alternate.png) · [Draft6 DC screenshot](results/screenshots/draft6/03-op-revised.png)

## 5. Choose capacitors, simulate, and revise

Draft14 uses CG = 24.7 nF, CD = 140.1 nF and CS = 22.10 µF. Its lower cutoff was around 200 Hz. Choosing each coupling network near 100 Hz did not give the whole amplifier a 100 Hz cutoff: their attenuation combines with the source-bypass response.

Draft6 increases **CG to 123 nF** and **CD to 1 µF**, keeping CS, the resistors and transistor size unchanged. The supplied AC plot places the lower edge near 100 Hz.

[Original capacitor calculations](notes/README.md#capacitor-sizing-and-frequency-response) · [Correction and supporting simulations](capacitor-revision.md)

## 6. Follow the signal and current through the circuit

The handwritten work follows the signal from the input to the gate, then through the transistor to the source, drain and load. It covers voltage and current amplitude, phase, DC offsets, capacitor charging and settling.

The calculation order is **gate voltage → transistor AC current → drain/source voltages → load current → output voltage**. This avoids using output voltage and load current to derive one another in a circle.

The source capacitor carries most of the 1 kHz AC source current. RS carries the DC current and a small AC ripple. CD and RL share the same series-branch current; the load has no steady DC voltage.

[Original transient calculations](notes/additional-collections.md#original-capacitors-247-nf-and-1401-nf) · [Corrected transient calculations](notes/README.md#startup-and-signal-flow-from-input-to-load) · [Side-by-side results](comparison.md)
