# Checked corrections and scope

The notebook photographs are the original working record. They have not been retouched to erase mistakes. Use the typed equations and the explicitly identified model below when reproducing results.

| Issue in the earlier discussion or handwritten approximations | Checked interpretation |
|---|---|
| Corrected-design transient evidence said to be missing | It exists: [five simulation photographs](additional-evidence.md#corrected-capacitor-transient-screen-photographs) and notebook pages 23–38. The stale table entry has been fixed. |
| Different gm/ro assigned to the two capacitor designs | Both notebook cases use gm = 8.340 mS and ro = 36 kΩ. The older square-law model and new grounded-bulk extraction are separate parameter sets, not capacitor-dependent gm changes. |
| Model file unavailable to a repository reader | The supplied full NMOS/PMOS [model card](../simulations/tsmc081.lib) is included with relative paths and input checksums. |
| Floating bulk in the archived ASC | Preserved as historical evidence. New CIR and ASC files explicitly ground the bulk. The new bias is approximately 335.991 µA, not the historical 457.264 µA. |
| All source AC current said to flow through CS | Most flows through CS at 1 kHz; RS has a finite AC ripple. Both share the source voltage. The DC capacitor current is zero in steady state. |
| Cursor value treated as sinusoidal amplitude | Subtract the DC offset to get the instantaneous AC departure. Fit a settled cycle, or use half the peak-to-peak range, to obtain an amplitude. Currents sampled at different times cannot be compared as simultaneous values. |
| Output voltage and load current used circularly | Solve the transistor equation for id, then vd, then iL = vd/(RL + ZCD), then vout = iL RL. vd and vout are different nodes. |
| Three capacitors each placed at 100 Hz assumed to give a 100 Hz overall cutoff | Each contributes loss; the complete transfer function determines the crossing. The CS bypass network also has a zero and interacts with the drain circuit. |
| The expression (0.707)^3 treated as exact for this amplifier | It describes three independent identical high-pass sections. This amplifier is not that exact network. Use the nodal solution or the complete simulated response. |
| 19.6 dB converted to about 9.91 V/V | 10^(19.6/20) = 9.5499 V/V. Its half-power amplitude is 6.7527 V/V and its half-power gain is 16.5897 dB. |
| A displayed lower-edge cursor treated as an exact cutoff | Use the same run's midband reference minus 3.0103 dB, then find the crossing. Historical cursor coordinates remain quoted as coordinates. |
| One A exp(−t/τ) used for every node | The three external capacitors generally give three coupled natural terms. [The startup calculation](../scripts/startup_model.py) derives their poles and coefficients with the initial state stated. |
| RS CS treated as the active source-node time constant | It is a branch RC product. The transistor's transconductances and the other circuit branches affect the actual poles. |
| Finite-capacitor startup treated as an initially uncharged circuit | A normal SPICE operating-point start precharges the capacitors. For the documented cosine case, the gate starts at its DC bias even though VIN starts at +2 mV. |
| Nominal GHz AC result treated as transistor fT or physical amplifier bandwidth | It is neither fT nor a measurement. Layout geometry and external loading are missing. The new report limits its interpretation. |

For the isolated gate network, with lower-case voltages denoting deviations from DC bias,

$$\tau_G\frac{dv_g}{dt}+v_g=\tau_G\frac{dv_{in}}{dt},\qquad \tau_G=R_GC_G.$$

The factor τG must remain on the derivative of the input. Some handwritten intermediate lines omit it. For VIN = Vm cos(ωt) and the documented normal operating-point initialization, vg(0) = 0 and

$$v_g(t)=\Re\left\{V_m\frac{j\omega\tau_G}{1+j\omega\tau_G}e^{j\omega t}\right\}
-\Re\left\{V_m\frac{j\omega\tau_G}{1+j\omega\tau_G}\right\}e^{-t/\tau_G}.$$

This is a first-order input-network approximation that neglects MOS gate capacitance. It is not the complete output startup solution. Likewise, using iCG = vg/RG relies on negligible MOS gate current; the BSIM AC run includes displacement currents in the internal capacitances.

The common notebook model now has a [reproducible three-pole startup result](shared-startup.json): its lower cutoffs are 186.000 Hz and 86.325 Hz. The [new BSIM validation](bulk-grounded/README.md) uses its own extracted parameters and records the discrepancy between the linear startup approximation and nonlinear simulation. These checked results do not retroactively turn every historical notebook number into an exact simulation match.

## Status of the fixes

Model availability, explicit bulk wiring, the missing-evidence label, same-model comparisons, startup equations, and nominal ngspice reproduction are addressed. The new result exposes a real design shortfall: the grounded-bulk circuit has approximately 16.32 dB gain, below the original approximately 20 dB goal. Further circuit redesign is a separate iteration; neither the model card nor the target has been changed to hide that result.

The new LTspice files still need execution in LTspice for a direct cross-simulator check. Noise, physical parasitics and process/temperature variations remain outside this nominal study's claims.
