import csv, subprocess, sys
out = subprocess.run([sys.executable, "reconcile.py", "registry.jsonl", "today.jsonl"],
                     capture_output=True, text=True, check=True).stdout
got = list(csv.reader(out.splitlines()))
want = list(csv.reader(open("expected.csv").read().splitlines()))
if got == want:
    print("PASS"); sys.exit(0)
print("FAIL"); print("got", got); print("want", want); sys.exit(1)
