import argparse, json, glob, os, shutil, subprocess, sys, tempfile

def run(code, name):
    with tempfile.TemporaryDirectory() as t:
        shutil.copy("sources/heart.csv", t)
        open(os.path.join(t, "s.py"), "w", encoding="utf-8").write(code)
        env = dict(os.environ, MPLBACKEND="Agg")
        try:
            r = subprocess.run([sys.executable, "s.py"], cwd=t, capture_output=True,
                               text=True, timeout=180, env=env)
        except subprocess.TimeoutExpired:
            return f"{name}: TIMEOUT"
        return None if r.returncode == 0 else f"{name}: {r.stderr[-600:]}"

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("--input", default="output/keys_json")
    a = a.parse_args()
    bad = 0
    for f in sorted(glob.glob(os.path.join(a.input, "key_*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        for k in ("modify", "write"):
            err = run(d[k]["code_solution"], f"{os.path.basename(f)}:{k}")
            print(err or f"OK {os.path.basename(f)}:{k}")
            bad += bool(err)
    sys.exit(1 if bad else 0)
