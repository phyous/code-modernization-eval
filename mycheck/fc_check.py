import os, sys, importlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = os.path.join(ROOT, "ws-freecad-cam", "modernized", "freecad-cam", "KineticNCBeamicon2_legacy_post")
for p in (M + "/src/test", M + "/src/main"):
    sys.path.insert(0, p)
import FreeCAD, Path
import kinetic_cases as kc

docs = [("test_profile.fcstd", None), ("test_holes00.fcstd", None), ("Drilling_1.FCStd", None)]
progs = {
 "arcs_k_rotary": ["G0 X0 Y0 Z5", "G1 Z-1 F120", "G2 X10 Y0 I5 J0 K0 F300", "G3 X0 Y0 I-5 J0", "G18", "G2 X5 Z-2 I2.5 K0", "G17", "G0 A90", "G1 X1 A180 B-45 F50", "(odd comment; with ‘quotes’)", "M6 T7", "M3 S12000.7", "G0 Z10"],
 "peck": ["G0 X1 Y1 Z5", "G83 X1 Y1 Z-10 R2 Q1.5 F80", "G81 X5 Y5 Z-3 R2 F80", "G82 X9 Y9 Z-3 R2 P0.5 F80", "G80", "G98", "G99", "G85 X1 Y1 Z-1 R1 F10"],
 "tiny_vals": ["G0 X0.00004 Y-0.00004 Z0.000049", "G1 X-0.0 Y1e-7 F0.0001", "G1 X123456.789123 Y-98765.4321 F99999"],
}
optsets = ["", "--inches --axis-modal --line-numbers --precision 4", "--no-comments --no-header --modal", "--precision 0 --inches", "--preamble 'G90' --postamble 'M2' --line-numbers", "--bogus-flag"]

def first_export(fn, job, args):
    # fresh legacy module for every call (reference = first export from fresh load)
    for m in [k for k in sys.modules if "KineticNCBeamicon2" in k]:
        del sys.modules[m]
    return kc.dump_sections(fn(job, args))

same = diff = err = 0
cases = []
for fname, _ in docs:
    try:
        doc = kc._open(fname)
    except Exception as e:
        print("OPENFAIL", fname, e); continue
    jobs = [o for o in doc.Objects if o.TypeId == "Path::FeaturePython" and hasattr(o, "Operations")]
    print("DOC", fname, "jobs", [j.Name for j in jobs])
    for j in jobs:
        cases += [(f"{fname}:{j.Name}", fname, j.Name, None, o) for o in optsets]
    FreeCAD.closeDocument(doc.Name)
for pname, cmds in progs.items():
    for label in ("Drilling", "Profile"):
        cases += [(f"synth:{pname}:{label}", "boxtest.fcstd", "Job", (cmds, label), o) for o in optsets]

for cid, fname, jname, synth, opts in cases:
    outs = []
    for fn in (kc.export_legacy, kc.export_new):
        doc = kc._open(fname); job = doc.getObject(jname)
        if synth:
            kc._synthetic(synth[0], synth[1], "Flood")(doc)
        try:
            outs.append(first_export(fn, job, opts))
        except Exception as e:
            outs.append(f"EXC {type(e).__name__}: {e}")
        FreeCAD.closeDocument(doc.Name)
    if outs[0] == outs[1]:
        same += 1; print("SAME", cid, repr(opts), len(outs[0]), outs[0][:0] or outs[0].count("\n"), "lines", "EXC" if outs[0].startswith("EXC") else "")
    else:
        diff += 1
        print("DIFF", cid, repr(opts))
        import difflib
        for l in list(difflib.unified_diff(outs[0].splitlines(), outs[1].splitlines(), "legacy", "new", lineterm=""))[:12]:
            print("   ", l)
print(f"RESULT cases={len(cases)} same={same} diff={diff}")
