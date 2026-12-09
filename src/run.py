"""Run notebooks from the terminal, top to bottom, and save their output.

    python src/run.py 02          # run notebooks/02_*.ipynb
    python src/run.py 03 04       # run 03 then 04

Same as opening a notebook and clicking Run All.
"""
import glob
import os
import subprocess
import sys

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

if len(sys.argv) < 2:
    print(__doc__)
    sys.exit()

for prefix in sys.argv[1:]:
    for path in sorted(glob.glob(f"notebooks/{prefix}*.ipynb")):
        print("Running", path)
        subprocess.run([sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook",
                        "--execute", "--inplace", path], check=True)
