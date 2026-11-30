---
id: stochastic-collocation-fabrication-variation
title: Uncertainty solver for fabrication variation in metasurfaces
short: A method that predicts how a metasurface's response spreads when fabricated sizes vary, without running thousands of full simulations.
field: photonics
tags:
- uncertainty-quantification
- stochastic-collocation
- metasurface
- fabrication
- full-wave
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Designers could see the likely spread of device performance before a mask is made, and design with margin on purpose.
target:
- metric: Mean and 95 % percentile interval of transmission for a metasurface with 5 random size errors, vs 10⁴ Monte Carlo runs of the reference solver, absolute error
  goal: ≤ 0.5 % on the mean, ≤ 1 % on the interval edges
- metric: Number of full-wave solves needed to reach that accuracy on a 10-parameter problem
  goal: ≤ 500
- metric: Wall time for the 10-parameter study, one 64-core CPU node
  goal: ≤ 12 h
compute: A 64-core CPU node and a full-wave solver that can run hundreds of cases. The reference Monte Carlo sets need many thousands of runs, and the benchmark keeper generates them.
starting_points:
- name: MEEP
  url: https://github.com/NanoComp/meep
  note: Full-wave solver that can serve as the fixed reference for each sample.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Fabrication never makes exactly the shape on the drawing. Feature sizes drift by a few nanometres from wafer to wafer, and the optical response of a metasurface drifts with them. Designers need the spread of performance, not one number.

A full-wave solve of one metasurface can take minutes to hours. A plain Monte Carlo study, which draws random sizes and solves each one, needs thousands of solves to get a stable spread. That is often too slow.

Stochastic collocation and polynomial chaos can do better. They fit the response to a small set of carefully chosen sample points, so far fewer solves are needed. The catch is that resonant structures respond sharply, so the output is not smooth in the inputs. Sparse grids must then refine where the response changes fast.

The task is an uncertainty method that returns accurate statistics with few full-wave solves, and that reports when its own answer is not reliable.

## Why it matters

Metasurface and optics engineers would use this before tape-out to set process tolerances and to see which feature needs tighter control. It turns a vague worry about variation into a number they can act on.

## The benchmark

Status: **needed**.

Reference statistics come from 10⁴ Monte Carlo runs of a fixed full-wave solver, MEEP, for each of 8 metasurface designs. The benchmark keeper creates these after the method is frozen, using random size errors the author never sees. The harness compares the mean and percentile interval, counts the full-wave solves used, and times the 10-parameter study on the stated node.

## What exists today

Polynomial chaos and stochastic collocation are standard in engineering uncertainty work, and sparse-grid libraries are widely used. Applying them to resonant optical structures is harder, because sharp resonances make the output non-smooth in its inputs. Most optics groups use Monte Carlo sampling or a few hand-picked corner cases. Few open tools combine adaptive sampling with an error estimate for resonant responses.

## Where to start

Begin with a device that has one smooth resonance and a two-parameter study. Compare Gauss-Hermite collocation with a sparse-grid method. Add adaptive refinement where the response changes fast, driven by a local error estimate. Then move to 5 and 10 random parameters and test on the held-out designs. Log every solve, so the reported solve count is honest.

## What counts

Meets the target when the mean, interval and solve-count lines pass on the held-out designs. Partial credit for a correct method with fewer solves than Monte Carlo that misses the interval line, or for a two-parameter study that meets accuracy.
