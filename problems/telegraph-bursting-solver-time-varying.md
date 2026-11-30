---
id: telegraph-bursting-solver-time-varying
title: Fast solver for bursty promoters with time-varying signals
short: A quick calculator for how often a gene switches on and off in bursts when its activation signal changes over time.
field: cells
tags:
- transcription
- bursting
- telegraph-model
- promoter
- gene-expression
difficulty: 27
benchmark: needed
status: open
reviewed: false
unlocks: Experimenters could predict the mRNA count distribution for a pulsed or ramped drug input before running a single-cell experiment, and choose the sampling times that best separate two models.
target:
- metric: Mean-count and variance error against exact stochastic simulation, for promoter inputs with up to 4 time-varying rates
  goal: ≤ 1% relative error
- metric: Time to compute the full count distribution over 24 time points, one laptop CPU
  goal: ≤ 1 s
- metric: Time to compute the same output on one H100 GPU for a batch of 10⁴ parameter sets
  goal: ≤ 10 s
compute: A laptop CPU for the core solver, and one GPU for large parameter sweeps. Reference values come from exact stochastic simulation, which needs a few CPU hours per parameter grid.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many genes do not switch on steadily. The promoter flips between an off state and an on state, and while it is on, messenger RNA is made in short bursts. This leads to a spread of mRNA counts from cell to cell that is far from the average. The standard two-state, or telegraph, model describes this well for a constant signal. Real signals change over time, and then the count distribution has to be recomputed at every time point.

The difficulty is that the usual exact methods are either slow or only work for steady conditions. Stochastic simulation gives correct answers but needs many runs to reach a smooth distribution. Moment equations are fast but lose the shape of the distribution, which is often the part that matters.

The ask is a solver that handles time-varying promoter rates with up to four rates, returns the full count distribution at many time points, and agrees with exact simulation to within a small error. It should run quickly on a laptop and scale across a large batch of parameters on a GPU, so experimenters can design pulse and ramp experiments.

## Why it matters

Systems biologists and quantitative biologists designing single-cell experiments would use it on day one. They could test whether a proposed drug pulse would produce a distinct mRNA pattern, and pick sampling times that separate two candidate promoter models before spending lab time.

## The benchmark

Status: **needed**.

Reference distributions come from exact stochastic simulation of the telegraph model with time-varying rates, run with a standard Gillespie-type code. A fresh grid of rate schedules is generated after the solver is frozen, and the benchmark keepers hold back the schedules so the authors cannot tune to them. The harness reports relative error in mean, variance and total variation distance, plus timing on one laptop CPU and one H100 GPU.

## What exists today

Analytic results exist for the telegraph model with constant rates, and moment closure methods handle time-varying rates quickly but lose accuracy in the tails. Stochastic simulation is exact but slow when many parameter sets are needed. Some solvers handle a single time-varying rate, but support for several simultaneous varying rates is limited. The gap is a fast, accurate and general distribution solver for many parameter sets at once.

## Where to start

Start with the constant-rate telegraph model and check your solver against known analytic results. Then add one time-varying rate using a finite-state projection of the chemical master equation, truncating the mRNA count at a level set by the test. Use a sparse time-stepping scheme and check the error as the truncation is refined. Move to several rates once one works, and only then write the GPU batch version.

## What counts

The target is met if the solver matches exact simulation within 1% for up to four time-varying rates and meets both timing targets. Partial credit goes to a constant-rate solver that matches analytic results and to a one-rate time-varying solver within 1%.
