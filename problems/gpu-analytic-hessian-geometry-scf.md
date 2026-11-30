---
id: gpu-analytic-hessian-geometry-scf
title: GPU analytic Hessians for Hartree-Fock and DFT
short: A graphics-card version of the second derivatives of the energy, used to test whether a structure is a stable minimum, with values checked against trusted codes.
field: chemistry
tags:
- gpu
- hessian
- vibrational frequencies
- second derivatives
- hartree-fock
difficulty: 36
benchmark: needed
status: open
reviewed: false
unlocks: Vibrational frequencies and thermodynamic corrections for medium molecules could be computed in hours on one graphics card instead of days.
target:
- metric: Maximum deviation in harmonic vibrational frequencies versus a trusted CPU reference code, same method and basis, held-out molecules
  goal: ≤ 1 cm⁻¹
- metric: Wall time for a Hessian of a 60-atom molecule with a double-zeta basis, one H100 GPU
  goal: ≤ 30 min
- metric: Speedup over the same Hessian on one 32-core CPU node with the reference code
  goal: ≥ 10 times faster
compute: A few CPU-months to derive, port and test the Hessian terms. Validation on several dozen molecules takes a day on one GPU.
starting_points:
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code with analytic Hessians on the CPU to serve as the reference.
- name: gpu4pyscf
  url: https://github.com/pyscf/gpu4pyscf
  note: GPU extension of PySCF that already provides some GPU derivative code to build on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The Hessian is the matrix of second derivatives of the energy with respect to atom positions. Its eigenvalues give the vibrational frequencies of a molecule, and its sign tells whether a structure is a stable minimum or a saddle point. Computing it by finite differences needs many energy evaluations and is very slow for medium molecules.

The problem is to write an analytic Hessian for Hartree-Fock or a density functional on a graphics card, so that the matrix is computed in one pass. It must match a trusted CPU code to a tight frequency tolerance on held-out molecules, and it must run in under an hour for molecules of about 60 atoms.

Fast Hessians would make frequency checks and thermodynamic corrections routine in every geometry study.

## Why it matters

Computational chemists need frequencies to confirm that a computed structure is a real minimum and to add thermal energy corrections to reaction energies. On day one, a team could confirm the structures in a reaction pathway in an afternoon rather than sending them to a queue.

## The benchmark

Status: **needed**.

Reference frequencies come from the analytic CPU Hessian in a trusted code, for the same method and basis, produced before the port is frozen. A held-out set of molecules is chosen once by the benchmark keepers. The harness compares harmonic frequencies, and times the Hessian of a 60-atom molecule on one H100 and on one 32-core CPU node.

## What exists today

Analytic Hessians for Hartree-Fock and some density functionals are available on CPUs in several codes. GPU Hessians are less common and cover a narrower set of methods. Frequencies from a correct Hessian agree with the reference to a fraction of a wavenumber, but numerical grid noise in density functionals can push the error up.

## Where to start

Start with Hartree-Fock on a small molecule and match the CPU frequencies. Port the two-electron derivative terms first, since they dominate the cost, and check each against the reference. Then add the exchange-correlation contribution and track the grid noise. Test on a set of molecules with well-known frequencies before the held-out run.

## What counts

A submission meets the target if held-out frequencies agree to 1 cm⁻¹ and a 60-atom Hessian runs within 30 minutes on one H100. Partial credit goes to a validated Hartree-Fock Hessian on the GPU and to an accurate density functional Hessian on small molecules.
