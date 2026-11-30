---
id: high-spin-rotating-mean-field-solver
title: High-spin mean-field solver for rotating nuclei
short: A solver for nuclei spinning at very high angular momentum, where rotation changes the shape and the pairing of the nucleons.
field: nuclear
tags:
- rotating-nuclei
- high-spin
- cranking
- mean-field
- pairing
difficulty: 80
benchmark: needed
status: open
reviewed: false
unlocks: The yrast line of heavy nuclei, the lowest energy at each spin, could be predicted reliably, which tells us how far nuclei can spin before they change shape.
target:
- metric: Energies of yrast states vs. measured high-spin levels, nuclei with A = 150 to 180, same functional
  goal: ≤ 300 keV mean error
- metric: Wall time for the yrast line up to spin 60 for one heavy nucleus, one 64-core CPU node
  goal: ≤ 24 hours
- metric: 'Test: the rotating solutions agree with a reference cranking code for three nuclei at fixed spin'
  goal: Pass
compute: Many rotating mean-field solutions at a range of spins, each on a three-dimensional grid. Needs a mean-field code with rotation and a set of measured levels.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a nucleus spins fast, the rotation changes its shape and weakens the pairing between nucleons. The lowest energy at each spin, called the yrast line, shows where the nucleus changes shape or loses pairing. Measured high-spin levels in heavy nuclei test these effects, and the cranking approximation is the standard tool. Its results depend on the functional, on the pairing treatment, and on the number of solutions tracked at each spin. Those choices are often made by hand, and the errors are rarely quoted. The problem asks for a solver that tracks the yrast line over a range of spins, with a clear treatment of the pairing and the shape, and agrees with measured levels.

## Why it matters

Nuclear structure groups studying high-spin states would use the yrast predictions to plan experiments and to interpret measured bands. On day one, a user computes the yrast line for one heavy nucleus and compares it with a measured band.

## The benchmark

Status: **needed**.

Reference data are measured high-spin levels in nuclei with mass numbers 150 to 180, and results from an established cranking code at fixed spins for three nuclei. The benchmark fixes the nuclei and the functional before the freeze. A held-out set of nuclei, chosen by the benchmark keepers after the freeze, is used for the final score. The harness reports level errors, the agreement with the reference at fixed spin, and the run time on one 64-core CPU node.

## What exists today

Cranked mean-field calculations have reproduced many measured yrast bands, and they show shape changes and pairing loss in several heavy nuclei. The tracking of states at each spin is often done by hand. Open codes exist for some of the steps, but a complete tracked yrast calculation with error reporting is not standard. The results for the highest spins are less well tested.

## Where to start

Choose one heavy nucleus with a well-measured yrast band. Compute the cranked solutions at a few spins with a standard functional, and compare the energies with the measured levels. Build the tracking step, so that each spin keeps the state that connects to the last one. Check the results against an established cranking code at fixed spin. Extend to a range of spins, and then to a second nucleus, documenting the pairing treatment at each step.

## What counts

The target is met when the yrast energies agree with measured levels within 300 keV on average for the held-out nuclei, the spin range runs within the time limit, and the fixed-spin checks pass. Partial credit goes to a correct yrast line up to moderate spins for one nucleus, with the tracking documented.
