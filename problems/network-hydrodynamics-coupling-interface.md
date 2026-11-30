---
id: network-hydrodynamics-coupling-interface
title: A coupling interface between nucleosynthesis networks and hydrodynamics
short: A software interface that lets a hydrodynamics code call a nucleosynthesis network inside each cell, with energy and composition kept consistent.
field: nuclear
tags:
- hydrodynamics
- nucleosynthesis
- coupling
- simulation
- multiphysics
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: Explosion and merger simulations could include the nuclear energy release and the composition in every cell, so that the heating and element yields come from the same model.
target:
- metric: Total energy conservation over a 3D test explosion with nuclear heating, relative change over the run
  goal: ≤ 10⁻³
- metric: Final element yields in the test explosion vs a reference run with a fully coupled code, mean relative error for 10 elements
  goal: ≤ 20 %
- metric: Wall time overhead added by the network coupling to the hydrodynamics cost, 512 cores on a CPU cluster
  goal: ≤ 30 %
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: Hydrodynamics on a large grid for many time steps, with a network call in each cell that needs heating. Typically days on a CPU cluster per model.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In an explosion or merger, nuclear reactions release heat and change the composition of the gas. Hydrodynamics codes move the gas, and network codes change its composition, but the two are often run separately or with a crude link. This can lose energy or give a wrong composition in the cells where the reactions matter most. The ask is an open interface that lets a hydrodynamics code call a network in each cell, returns the heating and the new composition, and keeps total energy and mass consistent. It must be tested in a three-dimensional problem against a reference run.

## Why it matters

Teams that model supernovae and mergers need the element yields and the heating from one consistent model. On day one, a team plugs the interface into its hydrodynamics code and runs a model that reports element yields and energy release together.

## The benchmark

Status: **needed**.

The reference is a coupled three-dimensional test explosion run with a fully coupled code on a fixed set of initial conditions. Benchmark keepers hold back a blind set of two further test problems that the author does not see. The harness checks energy conservation and element yields on those problems, and it measures the overhead on 512 cores of a CPU cluster.

## What exists today

Several astrophysics codes couple networks to hydrodynamics, usually in their own internal form. The coupling often uses simplified heating or a fixed set of elements. A general interface that different codes can share, with energy conservation tests, is not yet common.

## Where to start

Begin with a one-dimensional explosion and couple a small network to the hydrodynamics in each cell. Check energy conservation step by step. Add the rest of the network once energy is conserved. Then move to a three-dimensional test with the same interface, and compare its element yields with the reference run.

## What counts

Meeting the target means passing all four lines on the blind test problems. Partial credit goes to an interface that conserves energy in one dimension and reproduces the element yields of the reference run within 20 % in that case.
