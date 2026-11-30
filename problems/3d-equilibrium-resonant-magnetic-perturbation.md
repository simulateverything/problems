---
id: 3d-equilibrium-resonant-magnetic-perturbation
title: 3D equilibrium of a tokamak with applied magnetic perturbations
short: A solver for the shape of a tokamak plasma when coils add small three-dimensional magnetic ripples to it, which can calm or trigger edge instabilities.
field: plasma
tags:
- equilibrium
- 3d
- magnetic perturbation
- tokamak
- edge
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Ripple coil settings could be chosen by calculation to suppress edge bursts, rather than by trial on the machine.
target:
- metric: Island widths and field-line footprint vs a reference 3D equilibrium code, benchmark perturbation cases, relative difference
  goal: ≤ 15 %
- metric: Plasma response (perturbed field at the plasma edge) vs measured values from a public experiment, relative error
  goal: ≤ 25 %
- metric: Wall time for one 3D equilibrium with a full perturbation, one 64-core CPU node
  goal: ≤ 30 min
compute: A CPU node for each case, plus reference runs from a 3D equilibrium code on a cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A tokamak is built to be symmetric around its axis. Coils that add small three-dimensional fields, called resonant magnetic perturbations, break that symmetry on purpose. They can change the edge of the plasma, reducing the large bursts that damage the wall, but they can also create magnetic islands in the core.

Finding the equilibrium with such fields is harder than for a symmetric plasma, because the plasma responds to the perturbation and the response is part of the answer. Reference codes can do this, but each case is slow, and the results depend on how the plasma response is modeled.

The problem asks for a 3D equilibrium solver that includes the plasma response, matches a reference code on benchmark cases, and agrees with measured responses on public experiments.

## Why it matters

Edge and control groups use the perturbation coils on many tokamaks. On day one, a group could test coil phases and currents in a calculation before using them on the machine.

## The benchmark

Status: **needed**.

The reference is a set of 3D equilibrium runs from an established code, with island widths and footprints for benchmark perturbations. Measured plasma responses come from public experiment data. A held-out set of perturbation settings is generated after the solver is frozen. The harness compares island widths and footprints against the reference on that set, compares the response with the measured values, and times one case on one 64-core node.

## What exists today

Several codes compute 3D tokamak equilibria with applied perturbations, and they have been compared for a few cases. Each is run by a small group, and the modeling of the plasma response differs. Comparisons with measured responses exist, but the results vary with the plasma settings, and a fast tool that is checked across many settings is not available.

## Where to start

Start with a vacuum perturbation on a simple equilibrium and check the field-line footprint against the reference code. Then add the plasma response as a simple model and test its effect on the island widths. Compare with the measured response before adding complexity. Keep a list of the perturbation settings where the response model is least accurate.

## What counts

A solver that meets the island, response and timing targets on the held-out perturbation set meets the problem. Partial credit goes to a correct vacuum-field footprint with no plasma response, or to a solver that matches the reference on one device only.
