# Additional handwritten calculations and capacitor correction

These are the original supplied photographs, preserved without cropping, rotation or rewriting. Crossed-out work and arithmetic in a photograph remain part of the record; availability does not mean every equation is verified. The [comparison](../comparison.md) separates quoted notebook values from the common-parameter recalculation.

## Original capacitors: 24.7 nF and 140.1 nF

| Page | Topic | Original filename |
|---|---|---|
| [O01](original-transient-20261129/IMG_20261129_124959.jpg) | Original circuit and gate-side equivalent | `IMG_20261129_124959.jpg` |
| [O02](original-transient-20261129/IMG_20261129_125139.jpg) | Cosine input and initial gate/coupling-capacitor voltage | `IMG_20261129_125139.jpg` |
| [O03](original-transient-20261129/IMG_20261129_125201.jpg) | Gate resistance, time constant and five-time-constant estimate | `IMG_20261129_125201.jpg` |
| [O04](original-transient-20261129/IMG_20261129_125219.jpg) | Gate capacitor-current KCL and differential equation | `IMG_20261129_125219.jpg` |
| [O05](original-transient-20261129/IMG_20261129_125242.jpg) | Gate forced and natural response working | `IMG_20261129_125242.jpg` |
| [O06](original-transient-20261129/IMG_20261129_125314.jpg) | Input capacitor current at selected times | `IMG_20261129_125314.jpg` |
| [O07](original-transient-20261129/IMG_20261129_125338.jpg) | Drain DC current and drain voltage | `IMG_20261129_125338.jpg` |
| [O08](original-transient-20261129/IMG_20261129_125355.jpg) | Output capacitor DC voltage and initial state | `IMG_20261129_125355.jpg` |
| [O09](original-transient-20261129/IMG_20261129_125414.jpg) | Drain resistor current definition and output capacitor impedance | `IMG_20261129_125414.jpg` |
| [O10](original-transient-20261129/IMG_20261129_125449.jpg) | Output branch impedance and source capacitor impedance | `IMG_20261129_125449.jpg` |
| [O11](original-transient-20261129/IMG_20261129_125511.jpg) | Source parallel impedance RS ∥ CS | `IMG_20261129_125511.jpg` |
| [O12](original-transient-20261129/IMG_20261129_125536.jpg) | Source voltage, drain impedance and small-signal current model | `IMG_20261129_125536.jpg` |
| [O13](original-transient-20261129/IMG_20261129_125558.jpg) | Derivation of drain current from gate voltage, gm and ro | `IMG_20261129_125558.jpg` |
| [O14](original-transient-20261129/IMG_20261129_125658.jpg) | gm/ro values and complex drain impedance | `IMG_20261129_125658.jpg` |
| [O15](original-transient-20261129/IMG_20261129_125733.jpg) | Complex denominator of the drain-current equation | `IMG_20261129_125733.jpg` |
| [O16](original-transient-20261129/IMG_20261129_125803.jpg) | Drain-current amplitude and phase | `IMG_20261129_125803.jpg` |
| [O17](original-transient-20261129/IMG_20261129_125839.jpg) | Drain-current transient coefficient and late-time calculation | `IMG_20261129_125839.jpg` |
| [O18](original-transient-20261129/IMG_20261129_125859.jpg) | Drain current comparison and output-branch definitions | `IMG_20261129_125859.jpg` |
| [O19](original-transient-20261129/IMG_20261129_125929.jpg) | Load/output-capacitor current amplitude and phase | `IMG_20261129_125929.jpg` |
| [O20](original-transient-20261129/IMG_20261129_125946.jpg) | Load-current transient coefficient and final expression | `IMG_20261129_125946.jpg` |
| [O21](original-transient-20261129/IMG20261129125250.jpg) | Gate voltage and input-capacitor current expressions; last supplied page | `IMG20261129125250.jpg` |

The parameter page is O14 in this new index. These photo identifiers do not rename handwritten page numbers or the existing 01–38 appendix. The author confirmed gm = 8.340 mS and ro = 36 kΩ for both designs; some arithmetic uses rounded gm ≈ 8.33 mS.

## Why the capacitors were corrected

| Page | Topic | Original filename |
|---|---|---|
| [C01](capacitor-correction/IMG_20261111_225643.jpg) | Original lower-cutoff problem: whole-circuit target versus individual corners | `IMG_20261111_225643.jpg` |
| [C02](capacitor-correction/IMG_20261111_225752.jpg) | Half-power gain and original capacitor values | `IMG_20261111_225752.jpg` |
| [C03](capacitor-correction/IMG_20261111_225833.jpg) | Capacitor impedance and isolated coupling corners | `IMG_20261111_225833.jpg` |
| [C04](capacitor-correction/IMG_20261111_225911.jpg) | Combined attenuation explanation | `IMG_20261111_225911.jpg` |
| [C05](capacitor-correction/IMG_20261111_225934.jpg) | Selected change: CG to 123 nF, CD to 1 µF, CS unchanged | `IMG_20261111_225934.jpg` |
| [C06](capacitor-correction/IMG_20261111_225957.jpg) | Choice of a 20 Hz individual coupling corner | `IMG_20261111_225957.jpg` |
| [C07](capacitor-correction/IMG_20261111_230031.jpg) | Input loss at 100 Hz and CG ≈ 123.3 nF | `IMG_20261111_230031.jpg` |
| [C08](capacitor-correction/IMG_20261111_230053.jpg) | CD ≈ 0.701 µF estimate and choice of 1 µF | `IMG_20261111_230053.jpg` |
| [C09](capacitor-correction/IMG_20261129_145652.jpg) | Corrected schematic and midband gain | `IMG_20261129_145652.jpg` |

The (0.707)^3 example in the photographed notes illustrates accumulated losses for three independent identical high-pass sections. It is not the exact transfer function of this amplifier: the source-bypass network has a pole and a zero, and drain/source networks interact. The 20 Hz choice belongs to the coupling-capacitor reasoning; CS remains unchanged. See [the typed explanation](../capacitor-revision.md).

## Corrected-design work already in the repository

These pages use CG = 123 nF and CD = 1 µF. They must not be marked as missing.

| Existing pages | Work present |
|---|---|
| [23](original-pages/23-175808.jpg)–[28](original-pages/28-175911.jpg) | Corrected circuit, gate/input response, input-capacitor current |
| [29](original-pages/29-175944.jpg)–[30](original-pages/30-175950.jpg) | Gate time constant ≈ 7.94 ms and settling discussion |
| [31](original-pages/31-180438.jpg)–[33](original-pages/33-181824.jpg) | Source voltage and bypass-capacitor current |
| [34](original-pages/34-182243.jpg)–[35](original-pages/35-182249.jpg) | Drain waveform and output time constant |
| [36](original-pages/36-195437.jpg)–[38](original-pages/38-200128.jpg) | Output-capacitor/load current and drain voltage/current |

## Corrected-design simulation screen photographs

These are five photographs of LTspice transient plots, not handwritten continuation pages. All show CG = 123 nF and CD = 1 µF. [Trace descriptions and cursor readings](../results/additional-evidence.md#corrected-capacitor-transient-screen-photographs) connect them to the corrected-design calculations on pages 23–38.

| Photo | Original filename |
|---|---|
| [S01](supplementary-pages/01.jpg) | `IMG20260414180026.jpg` |
| [S02](supplementary-pages/02.jpg) | `IMG20260414181935.jpg` |
| [S03](supplementary-pages/03.jpg) | `IMG20260414181952.jpg` |
| [S04](supplementary-pages/04.jpg) | `IMG20260414195921.jpg` |
| [S05](supplementary-pages/05.jpg) | `IMG20260414200117(1).jpg` |
