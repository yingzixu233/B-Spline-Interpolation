# B-Spline Interpolation (C++ with Python bindings)

[![build-and-test](https://github.com/yingzixu233/B-Spline_Interpolation/actions/workflows/build.yml/badge.svg)](https://github.com/yingzixu233/B-Spline_Interpolation/actions/workflows/build.yml)

A small C++ library that evaluates B-spline basis functions and curves, and **finds the B-spline curve that passes exactly through a given set of points**. The library is exposed to Python with pybind11, and plots and an interactive spline editor are written in Python.

*Computation in Engineering II, Technical University of Munich, assignment 5. The task sheet is in [docs/](docs/assignment_cie2_exercise05_interpolation.pdf).*

![B-spline basis functions, curves of different degree, and an interpolating curve](docs/figures/bspline_overview.png)

## The problem

A B-spline curve generally does **not** pass through its control points (panel b). To make a cubic curve pass through given points $Q_0,\dots,Q_n$ (panel c), we need different control points $P_i$, which `interpolateWithBSplineCurve` computes in three steps:

1. **Parameter positions, centripetal method.** Each point gets a curve parameter $\bar t_k \in [0,1]$ spaced by the square root of the chord length:

   $$\bar t_0 = 0,\qquad \bar t_k = \bar t_{k-1} + \frac{\sqrt{|Q_k - Q_{k-1}|}}{\sum_j \sqrt{|Q_j - Q_{j-1}|}}$$

2. **Knot vector, averaging technique.** The first and last $p+1$ knots are 0 and 1. Each inner knot is the average of $p$ consecutive parameters: $u_{j+p} = \frac{1}{p}\sum_{i=j}^{j+p-1} \bar t_i$ for $j = 1,\dots,n-p$.

3. **Linear solve.** Assemble $N_{ki} = N_{i,p}(\bar t_k)$ and solve $N\,P_x = Q_x$ and $N\,P_y = Q_y$.

Invalid input (x and y of different length, a degree too high for the number of points) raises an exception, which reaches Python as a `ValueError` / `RuntimeError`.

## Repository layout

```
├── splinekernel/           # C++ library
│   ├── inc/, src/          # basisfunctions (Cox–de Boor), curve, interpolation
│   └── test/               # Catch2 unit tests
├── python/
│   ├── bindings/           # pybind11 module "pysplinekernel"
│   └── scripts/            # plots, interactive splineBuilder.py, make_figures.py
├── external/               # linalg (course library), Catch2, pybind11 (vendored)
├── docs/                   # task sheet, README figure
└── .github/workflows/      # CI: build, C++ tests, Python scripts
```

## Build and run

Requirements: CMake ≥ 3.10, a C++14 compiler, Python 3 with `numpy` and `matplotlib`.

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure      # C++ unit tests

cmake --install build                            # copies the module, libraries and scripts into build/install
cd build/install
python interpolateWithBSplineCurve.py            # panel (c)
python plotBSplineCurve.py                       # panel (b)
python plotBSplineBasis.py                       # panel (a)
python splineBuilder.py                          # interactive: click to add points, keys 1–9 set the degree
```

If CMake picks the wrong Python, add `-DPYTHON_EXECUTABLE=/path/to/python` to the first command. On Windows with Visual Studio, add `--config Release` to the build, test and install commands.

To regenerate the README figure from the repository root: `PYTHONPATH=build/install python python/scripts/make_figures.py`.

**Tested:** Ubuntu 24.04, GCC 13, Python 3.12–3.13 (all 248 C++ assertions pass). The CI runs the same steps on every push.

## Python API

```python
import pysplinekernel as sk

sk.evaluateBSplineBasis(t, i, p, knots)                  # N_{i,p}(t)
x, y = sk.evaluate2DCurve(ts, Px, Py, knots)            # points on a 2-D B-spline curve
(Px, Py), knots = sk.interpolateWithBSplineCurve([Qx, Qy], p)
```

## Screenshots

<img width="2193" alt="screenshot 1" src="https://github.com/user-attachments/assets/61826e09-8612-4c0b-823d-e7a1408c5f5c" />
<img width="2190" alt="screenshot 2" src="https://github.com/user-attachments/assets/d2a74a42-086d-4ce5-bd6f-c1a2f52a8f69" />
<img width="2190" alt="screenshot 3" src="https://github.com/user-attachments/assets/d695ee7e-bc31-40aa-87e9-4bfee6c7cfda" />
