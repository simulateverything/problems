---
id: diffusive-shock-acceleration-spectrum-solver
title: Solver for cosmic-ray spectra at nonlinear supernova shocks
short: A numerical method that predicts the energy spectrum of particles accelerated by a supernova shock, including their feedback on the shock.
field: astrophysics
tags:
- cosmic-rays
- diffusive-shock-acceleration
- shocks
- supernova-remnants
- transport-equation
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Models of cosmic-ray origin could include the feedback of accelerated particles on the shock, so that the particle spectrum that reaches Earth is predicted from the remnant's properties.
target:
- metric: Spectral index of accelerated protons vs a kinetic particle-in-cell reference at strong shocks, Mach numbers 10–100
  goal: within 0.02
- metric: Maximum particle energy vs the same reference, relative error
  goal: ≤ 20%
- metric: Wall time for one shock model over the full energy range, one 32-core CPU node
  goal: ≤ 10 min
compute: One model takes a CPU node for minutes. Parameter scans need a few CPU-days on a cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Shocks in supernova remnants accelerate charged particles to very high energies by bouncing them back and forth across the front. In simple theory, the particle spectrum is a power law with an index set by the shock's compression. In reality, the accelerated particles push on the gas ahead of the shock and change its structure, which makes the spectrum curve. Kinetic simulations resolve this but are slow and small. Remnant models need the particle spectrum for each shock, coupled to the gas dynamics. The task is to build a transport solver for the particle distribution that includes the nonlinear feedback on the shock, reproduces kinetic reference spectra at strong shocks, and runs fast enough to be used inside a remnant model.

## Why it matters

Teams modelling the origin of Galactic cosmic rays need to know how much energy shocks put into particles, and what spectrum results. A solver that includes feedback gives them spectra tied to the remnant's gas, not to a fixed index.

## The benchmark

Status: **needed**.

The reference is kinetic particle-in-cell simulations of strong shocks at several Mach numbers, with published spectral indices and cutoffs. Mach numbers not used in calibration are chosen after the solver is frozen. The harness reports the spectral index and cutoff errors against the reference, and the time for one model on a 32-core node.

## What exists today

Nonlinear diffusive shock acceleration models exist and are used in remnant studies, and they agree with kinetic simulations to a few percent in index at strong shocks. The feedback is often approximated, and agreement at weaker shocks is poorer. Few solvers are checked across the full range of Mach numbers.

## Where to start

Begin with a test-particle shock and a single Mach number. Solve the transport equation in the planar case and compare the index with the analytic value. Add the nonlinear feedback on the flow and check against one kinetic reference. Extend to other Mach numbers only after the first case passes.

## What counts

Meeting the target means matching the reference index to within 0.02 and the cutoff energy to within 20%, with one model in ten minutes on a 32-core node. Partial credit goes to a solver that meets the index target for test particles only.
