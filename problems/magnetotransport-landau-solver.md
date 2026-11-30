---
id: magnetotransport-landau-solver
title: A magnetotransport solver for metals in strong magnetic fields
short: A solver that predicts how a metal's resistance changes in a strong magnetic field, including the quantum oscillations.
field: quantum-matter
tags:
- magnetotransport
- landau levels
- magnetoresistance
- quantum oscillations
- transport
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Quantum oscillation and magnetoresistance data could be fitted with a model that treats the magnetic field and the interactions together.
target:
- metric: Magnetoresistance vs exact Landau-level calculation, 2D tight-binding model, relative error over the field range
  goal: ≤ 3 %
- metric: Position of quantum-oscillation peaks vs a converged reference, field range 10 to 45 tesla, max shift
  goal: ≤ 1 %
- metric: Wall time for a field scan of 100 points, one H100 GPU
  goal: ≤ 6 h
compute: Landau-level calculations over a fine field grid, with many states per field. A GPU is useful, and reference runs need a large CPU node.
starting_points:
- name: Kwant
  url: https://kwant-project.org
  note: Open Python code for quantum transport in tight-binding models, a good base for a field-resolved check.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a strong magnetic field, electrons in a metal form discrete Landau levels. The resistance then oscillates as the field changes, and the period of these oscillations reveals the shape of the Fermi surface. Interactions between electrons can shift and damp these oscillations, and the effect can be large in correlated metals.

Computing this for an interacting lattice model needs a method that handles the field exactly and the interactions with a controlled approximation. Simple semi-classical estimates miss the interaction effects, and full quantum calculations are limited to small systems.

The task is a solver that computes the magnetoresistance and quantum oscillations of a lattice model over a field scan, with interactions included. It should match exact calculations on small clusters and converged references on larger ones.

## Why it matters

Experimental teams studying quantum oscillations need model curves to fit their data. A solver that includes interactions lets them test whether a measured shift in oscillation frequency comes from the Fermi surface or from electron scattering.

## The benchmark

Status: **needed**.

Reference data come from an exact Landau-level calculation for a tight-binding model without interactions, and from a converged reference with a simple interaction. The benchmark uses fields and parameters fixed after the code is frozen, plus a second set of models held back for the final check. The harness reports the magnetoresistance error, the peak position shift, and the scan time on one reference GPU.

## What exists today

Semi-classical Lifshitz-Kosevich fits are the standard tool for quantum oscillations and are fast. They do not include strong interactions. Full quantum calculations in a field are accurate for small systems, but large lattices and strong interactions are hard to reach.

## Where to start

- Reproduce the Landau-level spectrum of a simple two-dimensional model at one field value.
- Compute the magnetoresistance over a field range, and compare with a semi-classical fit.
- Add a simple interaction, and check the shift in the oscillation peaks against the reference.
- Scale to a field scan on a GPU, and report the scan time.

## What counts

Meeting the magnetoresistance and peak-shift targets on the held-out models earns full credit. A solver that matches the non-interacting reference over the full field range earns partial credit.
