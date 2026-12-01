"""Reproduce the bulk-grounded BSIM3 cases with ngspice (not LTspice).

Run from any directory. Requires ngspice, numpy and matplotlib.
The checked-in model is never rewritten; simulator warnings are preserved.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from startup_model import solve as solve_startup

ROOT = Path(__file__).resolve().parents[1]
SIM = ROOT / "simulations"
CASES = ("original", "corrected")
OP_NAMES = ("vg_V", "vd_V", "vs_V", "id_A", "gm_S", "gds_S", "gmb_S",
            "vth_V", "vdsat_V", "supply_current_A")
TRAN_NAMES = ("time_s", "vin_V", "vg_V", "vd_V", "vs_V", "vout_V",
              "id_A", "ics_A", "icg_A", "icd_A")


def save_csv(path, names, values):
    with path.open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(names)
        w.writerows(values)


def crossing(f, db, level, rising):
    ix = np.flatnonzero((db[:-1] < level) & (db[1:] >= level) if rising else
                        (db[:-1] >= level) & (db[1:] < level))
    if len(ix) != 1:
        raise RuntimeError(f"Expected one {'lower' if rising else 'upper'} crossing, got {len(ix)}")
    i = ix[0]
    return float(10 ** (np.log10(f[i]) + (level-db[i]) / (db[i+1]-db[i]) *
                        np.log10(f[i+1]/f[i])))


def fit_fundamental(t, y):
    # Uniformly resample 20 complete periods; omit the duplicate last endpoint.
    tf = np.arange(8000, 10000) * 1e-5
    yf = np.interp(tf, t, y)
    matrix = np.column_stack((np.ones_like(tf), np.cos(2*np.pi*1000*tf),
                              np.sin(2*np.pi*1000*tf)))
    c = np.linalg.lstsq(matrix, yf, rcond=None)[0]
    return float(c[0]), complex(c[1], -c[2])


def run_case(exe, case, output, max_step):
    with tempfile.TemporaryDirectory(prefix="analog-spice-") as td:
        tmp = Path(td)
        # Use the same deck/topology as the portable circuit, replacing only
        # analysis commands with ngspice's export control commands.
        deck = (SIM / f"{case}-bulk-grounded.cir").read_text().split(".op")[0]
        deck += f""".control
set numdgt=15
set wr_singlescale
set wr_vecnames
op
show m1
wrdata {tmp}/op.txt v(g) v(d) v(s) @m1[id] @m1[gm] @m1[gds] @m1[gmbs] @m1[vth] @m1[vdsat] i(vdd)
ac dec 300 1 10G
wrdata {tmp}/ac.txt v(in) v(g) v(d) v(s) v(out)
save all @m1[id] @cs[i] @cg[i] @cd[i]
tran 2u 100m 0 {max_step}u
wrdata {tmp}/tran.txt v(in) v(g) v(d) v(s) v(out) @m1[id] @cs[i] @cg[i] @cd[i]
quit
.endc
.end
"""
        deck_path = tmp / "run.cir"
        deck_path.write_text(deck)
        result = subprocess.run([exe, "-b", str(deck_path)], cwd=SIM, text=True,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120)
        (output / f"{case}-ngspice.txt").write_text(result.stdout)
        if result.returncode or "Error:" in result.stdout or "Error on line" in result.stdout:
            raise RuntimeError(f"{case}: simulator error; inspect saved log")
        op = dict(zip(OP_NAMES, np.loadtxt(tmp / "op.txt", skiprows=1)[1:]))
        ac = np.loadtxt(tmp / "ac.txt", skiprows=1)
        tran = np.loadtxt(tmp / "tran.txt", skiprows=1)

    f = ac[:, 0]
    z = ac[:, 1::2] + 1j*ac[:, 2::2]
    gain = z[:, 4] / z[:, 0]
    db = 20*np.log10(abs(gain))
    mid = int(np.argmax(db))
    i1k = int(np.argmin(abs(f-1000)))
    assert abs(f[i1k]-1000) < 1e-5
    op["supply_current_A"] *= -1
    op["ro_ohm"] = 1/op["gds_S"]
    op["power_W"] = 1.8*op["supply_current_A"]
    op["vgs_V"] = op["vg_V"]-op["vs_V"]
    op["vds_V"] = op["vd_V"]-op["vs_V"]
    # Independent DC KCL checks include the bias divider's supply current.
    assert abs((1.8-op["vd_V"])/1400-op["id_A"]) < 1e-10
    assert abs(op["vs_V"]/218-op["id_A"]) < 1e-10
    assert abs(op["supply_current_A"]-op["id_A"]-1.8/282000) < 1e-10

    mean, fundamental = fit_fundamental(tran[:, 0], tran[:, 5])
    ac_peak = abs(gain[i1k])*0.002
    amp_error = 100*(abs(fundamental)/ac_peak-1)
    phase_error = np.degrees(np.angle(fundamental/(gain[i1k]*.002)))
    assert abs(amp_error) < 1.0, "Transient and AC output amplitudes disagree by >1%"
    assert abs(phase_error) < .5, "Transient and AC output phases disagree by >0.5 degree"
    # Low-frequency hand equation with parameters extracted from THIS bias,
    # now including body transconductance for the grounded bulk.
    cg, cd = ((24.7e-9,140.1e-9) if case == "original" else (123e-9,1e-6))
    s = 2j*np.pi*1000
    rg = 1/(1/182000+1/100000)
    vg = .002*s*cg*rg/(1+s*cg*rg)
    zs = 1/(1/218+s*22.1e-6)
    zd = 1/(1/1400+1/(10000+1/(s*cd)))
    drain = op["gm_S"]*vg/(1+(op["gm_S"]+op["gmb_S"])*zs+(zd+zs)*op["gds_S"])
    vo_hand = -drain*zd*10000/(10000+1/(s*cd))
    hand_error = 100*(abs(vo_hand)/ac_peak-1)
    assert abs(hand_error) < .1, "Extracted-parameter low-frequency equation differs by >0.1%"
    metrics = dict(op, gain_1k_dB=float(db[i1k]), gain_peak_dB=float(db[mid]),
                   gain_peak_frequency_Hz=float(f[mid]),
                   fL_Hz=crossing(f, db, float(db[mid]-10*np.log10(2)), True),
                   fH_Hz=crossing(f, db, float(db[mid]-10*np.log10(2)), False),
                   gain_100Hz_dB=float(db[np.argmin(abs(f-100))]),
                   gain_100kHz_dB=float(db[np.argmin(abs(f-100000))]),
                   ac_output_peak_V=float(ac_peak),
                   ac_output_phase_deg=float(np.degrees(np.angle(gain[i1k]))),
                   transient_output_peak_V=float(abs(fundamental)),
                   transient_output_mean_V=mean,
                   transient_vs_ac_amplitude_error_percent=float(amp_error),
                   transient_vs_ac_phase_error_deg=float(phase_error),
                   extracted_hand_output_peak_V=float(abs(vo_hand)),
                   extracted_hand_vs_ac_error_percent=float(hand_error),
                   simulator_transient_rows=len(tran), max_step_us=max_step)
    for j, name in enumerate(TRAN_NAMES[1:], 1):
        avg, ph = fit_fundamental(tran[:, 0], tran[:, j])
        metrics[f"tran_{name}_mean"] = avg
        metrics[f"tran_{name}_peak"] = abs(ph)
        metrics[f"tran_{name}_phase_deg"] = float(np.degrees(np.angle(ph)))
    linear, waveform = solve_startup(cg, cd, op["gm_S"], op["ro_ohm"], op["gmb_S"])
    sample = np.arange(10001)*1e-5
    difference = waveform(sample)-np.interp(sample,tran[:,0],tran[:,5])
    linear["full_100ms_output_RMS_error_V"] = float(np.sqrt(np.mean(difference**2)))
    linear["full_100ms_output_max_error_V"] = float(np.max(abs(difference)))
    metrics["extracted_linear_startup"] = linear
    save_csv(output / f"{case}-ac.csv", ("frequency_Hz","gain_dB","gain_phase_deg",
             "vin_real","vin_imag","vg_real","vg_imag","vd_real","vd_imag",
             "vs_real","vs_imag","vout_real","vout_imag"),
             np.column_stack((f, db, np.degrees(np.angle(gain)), ac[:,1:])))
    # Archive every 20 us for readable file size; simulation used <=2 us.
    times = np.linspace(0, .1, 5001)
    exported = np.column_stack([times]+[np.interp(times,tran[:,0],tran[:,j]) for j in range(1,10)])
    save_csv(output / f"{case}-transient.csv", TRAN_NAMES, exported)
    return metrics, (f,db), tran


def plots(output, acs, trans):
    plt.rcParams.update({"font.size":11,"svg.fonttype":"none","svg.hashsalt":"analog-design"})
    fig, ax = plt.subplots(figsize=(9,4.5), layout="constrained")
    for name,(f,db) in acs.items():
        ax.semilogx(f,db,label=name.capitalize())
    ax.axvline(100,color="grey",ls=":",label="100 Hz target")
    ax.set(xlim=(1,1e10),ylim=(-30,22),xlabel="Frequency (Hz)",ylabel="Gain magnitude (dB)",
           title="Bulk grounded · ngspice · supplied T58F BSIM3 model")
    ax.grid(True,alpha=.2); ax.legend()
    fig.savefig(output/"bode.svg",metadata={"Date":None}); plt.close(fig)
    fig, axes = plt.subplots(1,2,figsize=(11,4),layout="constrained")
    for name,t in trans.items():
        axes[0].plot(t[::10,0]*1e3,t[::10,5]*1e3,label=name.capitalize(),lw=.8)
        mask=t[:,0]>=.097
        axes[1].plot(t[mask,0]*1e3,t[mask,5]*1e3,label=name.capitalize())
    for ax in axes:
        ax.set(xlabel="Time (ms)",ylabel="Output (mV)"); ax.grid(True,alpha=.2)
    axes[0].set(xlim=(0,50),title="Startup (normal operating-point initialization)")
    axes[1].set(xlim=(97,100),title="Settled 1 kHz output"); axes[1].legend()
    fig.savefig(output/"transient.svg",metadata={"Date":None}); plt.close(fig)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ngspice",default="ngspice")
    p.add_argument("--output",type=Path,default=ROOT/"results"/"bulk-grounded")
    p.add_argument("--max-step-us",type=float,default=2.0)
    args=p.parse_args()
    exe=shutil.which(args.ngspice)
    if not exe: p.error("ngspice is not installed or --ngspice is not an executable")
    if not 0 < args.max_step_us <= 2: p.error("Use a positive maximum step no larger than 2 us")
    args.output.mkdir(parents=True,exist_ok=True)
    version=subprocess.run([exe,"--version"],text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,check=True).stdout
    (args.output/"simulator-version.txt").write_text(version)
    results={}; acs={}; trans={}
    for case in CASES:
        results[case],acs[case],trans[case]=run_case(exe,case,args.output,args.max_step_us)
    for key in OP_NAMES:
        assert np.isclose(results["original"][key],results["corrected"][key],rtol=1e-10,atol=1e-12), key
    (args.output/"summary.json").write_text(json.dumps(results,indent=2)+"\n")
    paths=[SIM/"tsmc081.lib",SIM/"common-source.inc"]+[SIM/f"{c}-bulk-grounded.cir" for c in CASES]
    save_csv(args.output/"input-sha256.csv",("path","sha256"),
             [(str(x.relative_to(ROOT)),hashlib.sha256(x.read_bytes()).hexdigest()) for x in paths])
    plots(args.output,acs,trans)
    for name in ("bode.svg", "transient.svg"):
        path = args.output / name
        path.write_text("\n".join(line.rstrip() for line in path.read_text().splitlines())+"\n")
    for c,r in results.items():
        print(f"{c}: ID={r['id_A']*1e6:.6f} uA, gain={r['gain_peak_dB']:.6f} dB, "
              f"fL={r['fL_Hz']:.6f} Hz, fH={r['fH_Hz']:.3f} Hz, "
              f"AC/transient amplitude difference={r['transient_vs_ac_amplitude_error_percent']:.5f}%")


if __name__ == "__main__":
    main()
