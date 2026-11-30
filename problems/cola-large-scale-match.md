---
id: cola-large-scale-match
title: A COLA-type simulator that matches N-body on large scales
short: A fast approximate simulator that moves particles with a mix of perturbation theory and a short simulation, and that agrees with full N-body runs at large scales.
field: cosmology
tags:
- cola
- approximate-simulator
- n-body
- perturbation-theory
- large-scale-structure
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Thousands of approximate boxes could be made for one full-run budget, which would make covariance and emulator training far cheaper.
target:
- metric: Matter power spectrum at k below 0.2 (h/Mpc) vs a full N-body reference with the same initial conditions, measured on one 64-core CPU node
  goal: ≤ 1%
- metric: Halo mass function above 10¹³ solar masses vs a full N-body reference, measured on one 64-core CPU node
  goal: ≤ 5%
- metric: Wall time for a 1024³ particle box, one 64-core CPU node, vs a full N-body run of the same box on the same node
  goal: ≤ 1/10 of the N-body time
compute: A CPU node for each approximate box. Full N-body references are needed for the accuracy lines.
starting_points:
- name: FastPM
  url: https://github.com/rainwoodman/fastpm
  note: A particle-mesh approximate simulator in the same family, useful as a base for comparison.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A full N-body run is accurate but expensive. Approximate simulators skip some of the detail to run much faster. COLA, short for COmoving Lagrangian Acceleration, is one approach. It applies a perturbation-theory displacement to particles and then uses a short, coarse simulation to correct the small scales.

The approximation works well on large scales. On small scales, and for halos above a set mass, the errors become larger. The question is how far the approximation can be pushed before the halo statistics that matter for surveys start to shift.

The ask: a COLA-type simulator that matches full N-body runs on large scales and for massive halos, with a clear list of the scales and masses where it fails.

## Why it matters

Survey analysis needs many simulated universes to estimate errors. On day one, a team would make a large set of approximate boxes and check the scatter of their statistics before buying full runs.

## The benchmark

Status: **needed**.

The reference is a full N-body run with the same initial conditions, from a validated code. Test boxes use seeds chosen after the simulator is frozen. The harness reports the power spectrum error below 0.2 h/Mpc, the halo mass function error above 10¹³ solar masses, and the wall time ratio, all on one 64-core CPU node.

## What exists today

COLA-type and particle-mesh simulators are used widely to make fast boxes, and several versions are public. They match N-body on large scales in many tests. Errors on small scales and for massive halos depend on the set-up, and those limits are sometimes not stated clearly in the documentation. Users often rerun a few full boxes to check each set of approximate ones.

## Where to start

Start with a public particle-mesh simulator and set it up as a COLA run. Compare the power spectrum and halo mass function with full N-body runs for several seeds. Tune the number of time steps and the coarse grid so that the large-scale error is small. Map where the error grows with scale and mass, and write those limits down. Then measure the wall time on one node against the full run.

## What counts

A solution meets the target when the power spectrum, halo mass function and time lines are all met on one 64-core CPU node. Partial credit goes to a simulator that meets the power spectrum line alone, with the limits in the halo line documented.
