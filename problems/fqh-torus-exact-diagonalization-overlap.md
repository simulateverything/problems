---
id: fqh-torus-exact-diagonalization-overlap
title: An exact diagonalization tool for fractional quantum Hall states on the torus
short: A tool that finds the ground states of electrons in a strong magnetic field on a torus and measures their overlap with trial wavefunctions.
field: quantum-matter
tags:
- fractional-quantum-hall
- exact-diagonalization
- torus
- laughlin-state
- overlap
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Theorists could check whether a proposed fractional quantum Hall state is the true ground state of a realistic interaction, on a standard finite geometry.
target:
- metric: Ground-state energy of the Laughlin ν = 1/3 state on a torus with 9 electrons, against the analytic value for the model interaction, relative error
  goal: ≤ 10⁻⁶
- metric: Overlap of the exact ground state with the Laughlin trial state on 9 electrons, against the reference value from an independent code, absolute error
  goal: ≤ 10⁻⁴
- metric: Wall time for the lowest 10 levels on a 12-electron torus at ν = 1/3, one 32-core CPU node
  goal: ≤ 4 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few CPU-hours on one node for the 12-electron case. Smaller tori run on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Electrons in a strong magnetic field can form fractional quantum Hall states, where the charge comes in fractions and the state has topological order. The Laughlin state at one third filling is the simplest example. Exact diagonalization on a torus is one of the main ways to check whether a proposed state is the true ground state for a realistic interaction.

The torus geometry removes edges, but the Hilbert space still grows quickly with electron number. Sector labels and momentum quantum numbers are needed to find the right state, and small errors in them change which state is picked.

The task is to write an exact diagonalization code for electrons on a torus in a magnetic field at fixed filling. It should find the ground state in the correct sector, compute its overlap with the Laughlin trial state, and match an independent code on held-out interactions.

## Why it matters

Researchers testing whether a fractional quantum Hall state is realised for a given interaction would use it on day one to get the overlap with the trial state, which is the standard figure of merit.

## The benchmark

Status: **needed**.

The Laughlin state energy for the model interaction is known analytically, which gives the 9-electron energy check. The overlap reference comes from an independent exact code on the same torus. Held-out interactions and electron numbers are chosen by the benchmark keepers after the code is frozen. Reference hardware is one 32-core CPU node. The harness reports the energy error, overlap error and run time.

## What exists today

Torus exact diagonalization is standard for fractional quantum Hall states, and many research codes compute overlaps. Public codes exist for common interactions, but the sector and momentum conventions differ between groups. Checks against a shared reference are not common.

## Where to start

Build the 6-electron torus at filling one third and check the Laughlin energy for the model interaction. Add the momentum sectors and confirm that the ground state appears in the expected sector. Extend to 9 electrons and compute the overlap with the Laughlin trial state. Compare with the independent code on the held-out interactions.

## What counts

Meets the target if the energy, overlap and time lines hold on held-out interactions. Partial credit goes to exact energy agreement on the 6-electron torus and to a 9-electron overlap within 10⁻³ of the reference.
