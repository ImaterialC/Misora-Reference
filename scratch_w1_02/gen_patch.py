#!/usr/bin/env python3
"""Generate git-compatible patch and run git apply --check."""
import difflib
import os
import subprocess
import sys

REPO = r"D:\Misora-Editor"
SCRATCH = r"D:\Reference\Misora-Reference\scratch_w1_02"

# Read original misora.py
with open(os.path.join(REPO, "misora.py"), "r", encoding="utf-8-sig") as f:
    misora_orig = f.readlines()

# Read patched misora.py (from compile-validated build)
with open(os.path.join(SCRATCH, "misora_patched_check.py"), "r", encoding="utf-8-sig") as f:
    misora_patched = f.readlines()

# __init__.py
with open(os.path.join(REPO, "__init__.py"), "r", encoding="utf-8-sig") as f:
    init_orig = f.readlines()
init_patched = list(init_orig)
for i, line in enumerate(init_patched):
    if '1.4.15.4' in line:
        init_patched[i] = line.replace('1.4.15.4', '1.4.15.5')
        break

# Generate diffs
init_diff = list(difflib.unified_diff(
    init_orig, init_patched,
    fromfile="a/__init__.py", tofile="b/__init__.py", n=3
))
misora_diff = list(difflib.unified_diff(
    misora_orig, misora_patched,
    fromfile="a/misora.py", tofile="b/misora.py", n=3
))

combined = init_diff + misora_diff
patch_path = os.path.join(SCRATCH, "stab_w1_02_partial.patch")
with open(patch_path, "w", encoding="utf-8", newline="") as f:
    for line in combined:
        f.write(line)

print(f"Patch written: {len(combined)} lines to {patch_path}")
print(f"Init diff hunks: {sum(1 for l in init_diff if l.startswith('@@'))}")
print(f"Misora diff hunks: {sum(1 for l in misora_diff if l.startswith('@@'))}")

# Run git apply --check
result = subprocess.run(
    ["git", "-C", REPO, "apply", "--check", patch_path],
    capture_output=True, text=True
)
print(f"\ngit apply --check exit code: {result.returncode}")
if result.stdout.strip():
    print(f"stdout: {result.stdout.strip()}")
if result.stderr.strip():
    print(f"stderr: {result.stderr.strip()}")

if result.returncode == 0:
    print("[OK] git apply --check PASSED — patch applies cleanly (read-only check)")
else:
    print("[FAIL] git apply --check FAILED")

# Verify repo is still clean
status = subprocess.run(
    ["git", "-C", REPO, "status", "--short", "--untracked-files=all"],
    capture_output=True, text=True
)
if status.stdout.strip():
    print(f"[WARN] Repo has changes: {status.stdout.strip()}")
else:
    print("[OK] Repo remains clean (zero modifications)")
