---
id: vainshtein-nonlinear-gravity-multigrid-solver
title: Multigrid solver for Vainshtein screening in nonlinear gravity
short: A fast numerical method for the nonlinear equations of a modified-gravity theory where the extra force is switched off by its own nonlinearity, checked against exact solutions.
field: cosmology
tags:
- vainshtein
- galileon
- multigrid
- modified-gravity
- nonlinear-pde
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: Cosmological simulations of DGP-type and galileon gravity could run at the resolution needed to test them on galaxy scales, rather than on coarse grids that hide the screening.
target:
- metric: Fifth-force profile around a spherical mass, max relative error against the exact spherically symmetric solution of the nonlinear equation, for 20 mass and coupling values
  goal: ≤ 1%
- metric: 'Convergence: relative change in the solution when the grid is doubled, for a periodic box of 512³ cells, one H100 GPU'
  goal: ≤ 0.5%
- metric: Wall time for one 512³ solve of the nonlinear equation, one H100 GPU
  goal: ≤ 60 s
compute: A GPU for development and testing, plus a reference grid code. Requires deep numerical analysis expertise. A multi-year effort for a team.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Some modified-gravity theories, such as DGP and galileon models, add an extra force that is switched off near dense objects by the nonlinear terms of the equations, a mechanism called Vainshtein screening. This is what lets them agree with Solar System tests while still changing predictions on cosmic scales.

Solving the nonlinear equation on a grid is hard. The screening happens in a thin region around each object, where the field changes very steeply. Standard linear solvers do not apply, and coarse grids smooth the transition away, which makes the screening look weaker than it is.

The problem asks for a solver for the nonlinear equation in a periodic box that converges with grid size, reproduces exact spherically symmetric solutions, and runs fast enough to use in cosmological simulations.

## Why it matters

Teams simulating galaxy and cluster formation in modified gravity would use it on day one. They could then test whether these theories are consistent with galaxy observations on the scales where screening matters.

## The benchmark

Status: **needed**.

Reference answers come from the exact spherically symmetric solution of the nonlinear equation, and from a high-resolution solve on a finer grid for periodic cases. Test cases are fixed before freezing. A held-out set of masses, couplings and box configurations is chosen by the benchmark keepers after freezing. The harness compares the fifth-force profile with the exact solution, measures convergence by doubling the grid, and times the 512³ solve on one H100 GPU.

## What exists today

Research codes have solved the Vainshtein equations for galaxy-scale problems and for cosmological boxes, usually with adaptive or multigrid methods. These are accurate in the cases they were built for, but convergence on periodic cosmological boxes is harder to demonstrate and is not always reported. A general solver with an exact-solution check and a convergence study across the mass range is not yet standard.

## Where to start

Start with the spherically symmetric equation and its exact solution, and build a one-dimensional solver that reproduces it to the target accuracy. Then move to three dimensions with a nonlinear multigrid smoother, and test on a single point mass in a periodic box. Measure convergence by doubling the grid, and add local refinement near the mass. Check the time per solve on one GPU once accuracy is in place.

## What counts

Meets the target if all three lines pass on the held-out set. Partial credit for the exact-solution test passed in one dimension only, or for a 3D solver converging with grid size without the screening threshold check.
