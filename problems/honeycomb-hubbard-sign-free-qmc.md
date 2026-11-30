---
id: honeycomb-hubbard-sign-free-qmc
title: Sign-free quantum Monte Carlo for the honeycomb Hubbard model
short: A sign-free Monte Carlo code for electrons on a honeycomb lattice, the geometry of graphene, that locates where electron interactions open a gap.
field: quantum-matter
tags:
- honeycomb-lattice
- hubbard-model
- graphene
- determinant-qmc
- sign-free
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could predict whether a given interaction strength opens a gap in graphene-like materials, a question that matters for designing electronic devices from layered carbon.
target:
- metric: Critical interaction strength for the onset of antiferromagnetic order on the honeycomb lattice, against a converged reference, relative error
  goal: ≤ 2%
- metric: Single-particle gap at the critical point on a 12×12 lattice, against a converged reference, absolute error
  goal: ≤ 0.02 t
- metric: Wall time for one 12×12 run at the target temperature to 0.2% statistical error, one H100 GPU
  goal: ≤ 24 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: One GPU for a day per interaction point. Scans of the interaction strength multiply this.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Graphene is a single layer of carbon atoms on a honeycomb lattice, and its electrons behave as massless Dirac particles. If the electrons repel each other strongly enough, they can order magnetically and open a gap. The interaction strength at which this happens is a key number, and theory disagrees on it.

At half filling the honeycomb Hubbard model is sign-free, so Monte Carlo gives exact answers up to noise. The hard part is the size of the lattice and the closeness of the transition, which need large systems and long runs. Earlier estimates differ by enough to matter for device design.

The task is to write a Monte Carlo code for the honeycomb Hubbard model that gives the critical interaction strength and the gap at the transition, on lattices large enough to fix the answer within the target.

## Why it matters

Physicists designing graphene-based devices and studying interaction effects in Dirac materials would use it on day one to find the interaction strength at which the gap opens, and to compare with transport or spectroscopy.

## The benchmark

Status: **needed**.

The reference is a converged determinant QMC result from an independent code on the same lattices and temperatures, with a finite-size extrapolation. The benchmark keepers choose held-out lattice sizes and temperatures after the code is frozen. Reference hardware is one H100 GPU. The harness reports the critical coupling error, the gap error and the run time.

## What exists today

Determinant QMC for the honeycomb Hubbard model has been done in several research codes, and it is a standard benchmark for sign-free methods. Results for the critical coupling have moved as lattices grew, and the extrapolation is the main source of uncertainty. Open codes with a documented, reproducible extrapolation are limited.

## Where to start

Reproduce the energy and double occupancy on a 4×4 honeycomb lattice against a known reference. Add a finite-size scan for the staggered magnetisation and locate the transition at one size. Extend to 12×12 and run the held-out sizes. Document the extrapolation method and its error.

## What counts

Meets the target if the critical coupling, gap and time lines hold on held-out lattice sizes. Partial credit goes to a 4×4 result that matches the reference energy and to a critical coupling within 5% on a finite-size scan.
