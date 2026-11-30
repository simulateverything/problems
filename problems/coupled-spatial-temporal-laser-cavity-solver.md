---
id: coupled-spatial-temporal-laser-cavity-solver
title: A coupled spatial and temporal solver for laser cavities
short: A fast simulator that follows the light inside a laser cavity across both its shape and its timing, so designers can see how the beam settles.
field: photonics
tags:
- laser-cavity
- spatiotemporal
- gain-dynamics
- gpu
- mode-competition
difficulty: 78
benchmark: needed
status: open
reviewed: false
unlocks: Laser designers could predict beam shape, pulse timing and instability for a new cavity in a day, instead of building a prototype to find out.
target:
- metric: Steady-state output power and near-field beam profile, against a trusted time-domain code run to convergence on the same 2D transverse grid, for a set of standard test cavities
  goal: Within 5 % in power and overlap ≥ 0.98 with the reference profile
- metric: Pulse-to-pulse timing jitter in a passively mode-locked test cavity, against a reference time-domain run
  goal: Within 10 % of the reference RMS jitter
- metric: Wall time for a 512 × 512 transverse grid run for 10⁴ round trips, one H100 GPU
  goal: ≤ 30 min
compute: A GPU workstation for each run, with many runs for parameter sweeps. Each round trip couples a field solver, a gain model and a timing model, so the cost per run is high.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A laser is a loop of light that bounces between two mirrors and gains energy each time it passes through a gain medium. The beam's shape across the cavity and the timing of its pulses depend on each other. A hot spot in the gain can pull the beam into a new shape, and that shape changes how the gain is used on the next pass.

Most design tools treat space and time separately. Some model the beam's shape in a steady state, and others model pulse timing along a single line. Neither captures the coupling, which decides whether a laser runs cleanly or breaks into unstable noise. Full time-domain runs on a transverse grid are accurate, but a single case can take days.

The ask is a GPU solver that tracks the transverse field, the gain and the pulse timing together, round trip by round trip. It should match trusted reference runs on standard cavities and reproduce known instabilities, such as the onset of spatial mode competition, in a fraction of the time.

## Why it matters

Laser designers and photonics engineers would use it on day one. They would enter a cavity layout and a gain profile, run a sweep, and see which designs give a stable beam and a clean pulse train. This narrows the list before a costly build in the lab.

## The benchmark

Status: **needed**.

Reference runs come from a trusted time-domain code applied to a set of standard cavities, solved to convergence on the same grid. A held-out set of cavities, including a few with gain shapes not used in development, is kept as a hidden set by the benchmark keepers and not released to developers. Where published measurements of beam profile and output power exist for test lasers, they add a second check.

The harness reports output power, overlap with the reference profile and pulse timing jitter, and times one run on the reference GPU.

## What exists today

Commercial and academic laser design codes cover parts of the problem well. Steady-state mode solvers handle the beam shape, rate-equation models handle gain and power, and time-domain pulse codes handle timing. Few open tools couple the transverse field, the gain and the timing in one run. Coupled research codes exist, but they are slow and are usually tested on only a few cases, so their accuracy across many cavities is hard to check.

## Where to start

Begin with a two-dimensional transverse grid for a simple cavity with one gain medium and a fixed output mirror. Add a gain model that depends on local intensity, so that spatial hole burning can appear. Then add a saturable absorber for mode locking and a timing model for each round trip. Check each piece alone against a known analytic or reference result before coupling them. Use Gaussian mode propagation as an early test. Port the heavy transverse update to the GPU last, once the physics matches.

## What counts

Meeting the target needs the accuracy lines and the speed line together, on the stated hardware. Partial credit goes to a verified steady-state solver that matches the reference beam profile, and to a coupled run that reproduces the reference pulse timing on one standard cavity.
