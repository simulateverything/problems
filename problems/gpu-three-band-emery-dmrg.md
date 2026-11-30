---
id: gpu-three-band-emery-dmrg
title: DMRG for the three-band Emery model on wide cylinders
short: A density matrix renormalization group code for the three-band model of copper oxide layers, run on wide cylinders with a GPU.
field: quantum-matter
tags:
- dmrg
- emery-model
- copper-oxide
- cylinders
- gpu
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could compare the simplest realistic model of copper oxide layers with experiments on a scale that makes the results trustworthy in the two-dimensional limit.
target:
- metric: Ground-state energy per unit cell on a 4-leg cylinder, against a converged reference at higher bond dimension, relative error
  goal: ≤ 10⁻³
- metric: Hole density in the ground state, against the input filling on a 6-leg cylinder, absolute error
  goal: ≤ 0.2%
- metric: Wall time for a 6-leg, 3-band cylinder at bond dimension 4000, one H100 GPU
  goal: ≤ 48 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: One GPU for several days per parameter point. Memory grows fast with bond dimension and leg count.
starting_points:
- name: ITensor
  url: https://itensor.org
  note: An open tensor network library with DMRG tools that a three-band model code can build on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The Emery model is a simple picture of the copper and oxygen orbitals in copper oxide layers. It has more orbitals per cell than the single-band Hubbard model, and its ground state is harder to pin down. Researchers use it to ask what the basic electronic structure of these layers looks like.

The usual approach, density matrix renormalization group, works best on narrow strips. Strips of two or four legs can be off by enough to change the physics. Wider cylinders need much larger bond dimensions, and each extra orbital makes the state bigger.

The task is to write a DMRG code for the three-band model that runs on wide cylinders, with enough accuracy to trust its energies and hole densities. It should be checked against converged reference runs.

## Why it matters

Theorists studying copper oxide layers would use it on day one to test whether a proposed mechanism survives in a realistic three-orbital model, rather than only in a single-band one.

## The benchmark

Status: **needed**.

Reference energies come from converged DMRG runs at higher bond dimension on the same cylinders, produced by the same code with a stricter truncation. The benchmark keepers choose the held-out cylinders and fillings after the code is frozen. Reference hardware is one H100 GPU. The harness reports the energy error, the hole density error and the run time.

## What exists today

DMRG has been applied to the three-band model on narrow cylinders in research codes, and the results are useful there. Wider cylinders are costly and need large bond dimensions. Open codes that handle the three-band model with symmetry and a GPU are not standard, so most results come from specialist groups.

## Where to start

Set up a two-leg three-band cylinder and reproduce a published energy. Add symmetry for particle number and spin, and check that the sector stays fixed. Scale to four legs, then six, and track the energy against bond dimension. Use the hole density as a second check, and report the cases where the energy is not converged.

## What counts

Meets the target if the energy, hole density and time lines hold on held-out cylinders. Partial credit goes to a code that reproduces a published four-leg energy and to a six-leg run converged within the energy target.
