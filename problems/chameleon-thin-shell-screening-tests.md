---
id: chameleon-thin-shell-screening-tests
title: Numerical test suite for chameleon screening solvers
short: A set of exact-solution checks that show whether a code for screened fifth forces gets the answer right near massive objects.
field: cosmology
tags:
- screening
- chameleon
- modified-gravity
- numerical-tests
- fifth-force
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Simulation teams could tell which screening codes are trustworthy inside galaxies and clusters, where the fifth force is supposed to vanish.
target:
- metric: Fifth-force profile around a spherical mass, max relative error against the exact thin-shell solution, for 20 mass and coupling values
  goal: ≤ 1%
- metric: 'Screening threshold: error in the mass at which the fifth force switches off, against the exact thin-shell value, 20 coupling values'
  goal: ≤ 2%
- metric: Wall time for one test case on a 256³ grid, one H100 GPU, with the suite run for all cases
  goal: ≤ 60 s per case
compute: A GPU or cluster for the solver runs, plus the analytic reference formulas. Several months of work for a strong team.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Chameleon theories add a scalar field that changes its behaviour with the local density. In dense places such as the Milky Way or galaxy clusters, the field is pinned to a value that hides its force. In sparse places, the force is large. This screening lets such theories pass tests of gravity in the Solar System, while leaving a signal on cosmological scales.

Simulation codes solve a nonlinear equation for the field on a grid, and the screening depends on steep changes near the edges of dense objects. A code can reproduce the screening in a rough way and still get the threshold or the size of the force wrong, which changes conclusions about the model.

The problem asks for a test suite that compares the solver against exact or high-precision thin-shell solutions, and that fixes the screening threshold, the fifth-force profile and the convergence with grid size.

## Why it matters

Teams running screened-gravity simulations would use the suite on day one to check their code before trusting its output. Survey teams would use the results to decide which predictions near galaxies can be trusted.

## The benchmark

Status: **needed**.

Reference answers come from the exact thin-shell solution of the chameleon equation, which is an analytic formula, and from a high-resolution run at 1024³ for cases where no exact solution exists. Test cases are fixed before freezing. A held-out set of masses and couplings is chosen by the benchmark keepers after freezing. The harness compares the fifth-force profile and the screening threshold, and checks convergence with grid size on one H100 GPU.

## What exists today

Several simulation codes implement chameleon and related screening, and some have been compared with thin-shell solutions in the literature. These checks are usually made for one or two cases, and convergence is not always reported. A shared suite with a blind set and a standard report on the threshold and profile is not yet in common use.

## Where to start

Start with the thin-shell solution for a single spherical mass, and reproduce it on a uniform grid. Then refine the grid around the shell to test convergence. Add the screening threshold as a function of mass and coupling. Make the suite produce a short table for each code tested, and keep a private set of cases for the blind check.

## What counts

Meets the target if all three lines pass on the blind set. Partial credit for the profile test without the threshold, or for exact agreement in one coupling regime only.
