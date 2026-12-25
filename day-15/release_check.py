# day-15/release_check.py  - run:  python day-15/release_check.py   (then the git lines it prints)
import pathlib, subprocess, sys

need = ["README.md", "project/PLAN.md", "project/search.py", "project/app.py", "project/test_search.py", "project/requirements.txt"]
ok = True
for f in need:
    there = pathlib.Path(f).exists(); ok &= there
    print(("OK      " if there else "MISSING ") + f)
r = subprocess.run([sys.executable, "test_search.py"], cwd="project", capture_output=True, text=True)
last = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-200:]
print("Tests:", last)
print("\nReady to release!" if ok else "\nFix the missing files first.")
print("Next run:\n  git add .\n  git commit -m \"Campus FAQ bot v1.0\"\n  git tag v1.0\n  git push origin main --tags")
