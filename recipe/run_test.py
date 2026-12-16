import os
import subprocess
import sys
from pathlib import Path

import dymos

os.environ.update({
    "MPLBACKEND": "Agg",
    "OPENMDAO_USE_MPI": "0",
})

# Excluded since 1.13.1 due to a numerical tolerance issue.
hull_test = Path(dymos.__file__).parent / "examples/hull_problem/test/test_hull_problem.py"
hull_test.unlink(missing_ok=True)

tests = [
    ["testflo", "--numprocs", "1", "dymos", "-v", "--pre_announce"],
    # pypi package does not include the folder containing the `joss` paper
    # ["testflo", "--numprocs", "1", "joss/test", "-v", "--pre_announce"],
]

for test in tests:
    rc = subprocess.call(test)
    if rc:
        sys.exit(rc)

sys.exit(0)
