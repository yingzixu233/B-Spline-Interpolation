"""Regenerate the README figures without opening any windows.

    python make_figures.py [output_dir]      (default: docs/figures in the repository root)

Needs the compiled pysplinekernel module on PYTHONPATH (see README).
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy

import pysplinekernel

here = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "..", "..", "docs", "figures")
os.makedirs(out, exist_ok=True)

fig, axes = plt.subplots(1, 3, figsize=(15, 4.4))

# (a) cubic B-spline basis functions (same setup as plotBSplineBasis.py)
p, U = 3, [0.0, 0.0, 0.0, 0.0, 0.5, 1.0, 1.0, 1.0, 1.0]
x = numpy.linspace(0.0, 1.0, 201)
for i in range(len(U) - p - 1):
    axes[0].plot(x, [pysplinekernel.evaluateBSplineBasis(xj, i, p, U) for xj in x], label=f"$N_{{{i},3}}$")
axes[0].set_title("(a) Cubic basis functions, U = [0,0,0,0,½,1,1,1,1]")
axes[0].set_xlabel("t"); axes[0].legend(fontsize=8); axes[0].grid(alpha=0.3)

# (b) one control polygon, four polynomial degrees (same setup as plotBSplineCurve.py)
t = numpy.linspace(0.0, 1.0, 201)
P = [[1.5, 2.0, 2.5, 1.0, 1.0], [1.0, 0.5, 2.0, 2.5, 0.5]]
knots = {1: [0, 0, .25, .5, .75, 1, 1], 2: [0, 0, 0, .33, .66, 1, 1, 1],
         3: [0, 0, 0, 0, .5, 1, 1, 1, 1], 4: [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]}
axes[1].plot(P[0], P[1], "--x", color="0.6", lw=1.0, label="control polygon")
for deg, Uk in knots.items():
    xc, yc = pysplinekernel.evaluate2DCurve(t, P[0], P[1], [float(k) for k in Uk])
    axes[1].plot(xc, yc, label=f"p = {deg}")
axes[1].set_title("(b) Same control points, degree 1–4")
axes[1].legend(fontsize=8, loc="upper right"); axes[1].set_xlim(0.9, 3.4); axes[1].grid(alpha=0.3)

# (c) interpolation (same setup as interpolateWithBSplineCurve.py)
Q = [[0.0, 3.0, -1.0, -4.0, -4.0, -3.0], [0.0, 4.0, 4.0, 0.0, -3.0, -3.0]]
ctrl, Uq = pysplinekernel.interpolateWithBSplineCurve(Q, 3)
xc, yc = pysplinekernel.evaluate2DCurve(t, ctrl[0], ctrl[1], Uq)
axes[2].plot(ctrl[0], ctrl[1], "r--x", lw=0.8, label="computed control points P")
axes[2].plot(xc, yc, "b", label="interpolating cubic B-spline")
axes[2].plot(Q[0], Q[1], "ko", label="given points Q")
axes[2].set_title("(c) Curve through 6 given points")
axes[2].legend(fontsize=8); axes[2].set_aspect("equal"); axes[2].grid(alpha=0.3)

fig.tight_layout()
path = os.path.join(out, "bspline_overview.png")
fig.savefig(path, dpi=130)
print("saved", path)
