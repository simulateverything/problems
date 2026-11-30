---
id: multiple-time-step-protein-md-integrator
title: Protein simulations at 5 femtoseconds per step without energy drift
short: A way to take longer steps in a molecular simulation of a protein while keeping the energy stable and the motions correct.
field: biology
tags:
- molecular dynamics
- integrator
- time step
- constraints
- numerical stability
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Each simulation would reach a given time in fewer steps, which cuts the cost of every free energy and sampling study by a useful factor.
target:
- metric: Energy drift over 100 ns, a solvated 50,000-atom protein system, vs a reference 2 fs integrator
  goal: ≤ 1 kcal/mol per ns per degree of freedom
- metric: Agreement of the time-averaged distribution of backbone torsions with a 2 fs reference, 20 held-out proteins
  goal: KL divergence ≤ 0.05 per residue
- metric: Simulation speed-up at 5 fs vs 2 fs, one H100 GPU, same system
  goal: ≥ 2×
- metric: Licence
  goal: OSI-approved, builds from source
compute: Engineering work for a few weeks. Tests need a few GPU-days.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: A GPU molecular dynamics library where a new integrator would plug in.
- name: GROMACS
  url: https://github.com/gromacs/gromacs
  note: A widely used MD engine with several integrators and constraint schemes to compare with.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Molecular dynamics moves atoms in tiny time steps, usually about two femtoseconds, because the fastest bond vibrations are quick. Longer steps would save a lot of time, but they make the simulation unstable and can distort the motions that matter for a protein.

The usual fix is to constrain the fastest bonds and to split the forces into fast and slow parts. Those tricks already reach about four or five femtoseconds in many runs, yet the energy drift and the protein's motions depend on the details, and results can differ between proteins.

The task is to build an open integrator that reaches five femtoseconds per step on realistic protein systems, with energy drift and motion statistics that match a fine-step reference.

## Why it matters

Anyone who runs long protein simulations, such as drug-binding studies or conformational studies. They use it on day one to shorten a run by a factor of two, with the same science and a clear check that the physics has not changed.

## The benchmark

Status: **needed**.

Use a solvated protein system of about 50,000 atoms and a set of held-out proteins, all simulated with a 2 femtosecond reference integrator. Measure energy drift over 100 ns and the distribution of backbone torsions against the reference. Time the speed-up at 5 femtoseconds on one H100 and report the median.

## What exists today

Hydrogen mass repartitioning and rigid-bond constraints already allow steps of about four to five femtoseconds in many protein simulations. Some energy drift and sampling artefacts are reported for these settings, and the limits depend on the force field and the system. Few open integrators have been checked for both drift and motion statistics across many held-out proteins.

## Where to start

Start from a standard constrained integrator and measure drift at 4 and 5 femtoseconds on a few proteins. Add a force-splitting scheme for the slow long-range terms, and check the drift on each change. Compare backbone torsion distributions with the 2 femtosecond reference on a held-out set. Keep the scheme simple enough to be run from a standard MD engine.

## What counts

Meeting all targets earns full credit. Partial credit goes to an integrator that meets the drift target at 4 femtoseconds with the same motion statistics, even if the 5 femtosecond target is missed.
