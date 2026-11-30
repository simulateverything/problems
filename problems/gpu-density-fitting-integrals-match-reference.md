---
id: gpu-density-fitting-integrals-match-reference
title: GPU density fitting that matches reference codes
short: A graphics-card version of the most time-consuming integral step in quantum chemistry, checked to give the same numbers as trusted codes.
field: chemistry
tags:
- gpu
- density fitting
- integrals
- hartree-fock
- quantum chemistry
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Routine Hartree-Fock and density functional runs on medium molecules could finish in minutes on one graphics card, instead of hours on a server.
target:
- metric: Maximum deviation in Coulomb and exchange matrix elements versus a trusted CPU reference code on held-out molecules, same basis and auxiliary basis
  goal: ≤ 10⁻⁷ hartree
- metric: Wall time for a Hartree-Fock single point on a 200-basis-function molecule, one H100 GPU
  goal: ≤ 60 s
- metric: Speedup over the same calculation on one 32-core CPU node with the reference code
  goal: ≥ 10 times faster
compute: A few CPU-weeks to write and test the kernel, then a short validation run for each test molecule. A single GPU is enough.
starting_points:
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code with density fitting on the CPU, a trusted reference for every number the GPU port produces.
- name: gpu4pyscf
  url: https://github.com/pyscf/gpu4pyscf
  note: GPU extension of PySCF that already ports several of these steps and shows what has been done.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most of the run time in a Hartree-Fock or density functional calculation goes into the two-electron integrals, which describe how pairs of electrons repel each other. Density fitting reduces this cost by writing the pairs in terms of a smaller set of auxiliary functions, but the remaining integral steps are still heavy.

The problem is to port these density-fitted integral steps to a graphics card in a way that gives the same matrix elements as a trusted CPU code, to a tight tolerance. The port must also keep memory use within the card, so that molecules with a few hundred basis functions fit on one GPU.

A reliable GPU kernel would give chemists a fast self-consistent field solver that they can trust on their own molecules.

## Why it matters

Chemists running screening studies of many molecules need Hartree-Fock and density functional energies at scale. On day one, a group screening a library of two hundred candidate ligands could finish the set in an afternoon on one GPU.

## The benchmark

Status: **needed**.

Reference matrices come from the CPU density fitting code with the same basis and auxiliary sets, generated before the port is frozen. A held-out set of molecules is chosen once by the benchmark keepers and never used in development. The harness compares matrix elements against the reference, and times a 200-basis-function Hartree-Fock single point on one H100 GPU and the same calculation on one 32-core CPU node.

## What exists today

GPU versions of density fitting exist in several open codes and can run standard calculations much faster than CPU code for medium molecules. Their accuracy is usually close to the reference, but the tolerance and the memory limits differ between codes. Multi-GPU scaling is less developed for small molecules.

## Where to start

Start with the Coulomb matrix only and compare every element with the CPU result on a small molecule. Add the exchange matrix and check the error at each step. Profile the kernel to find the step that limits memory or time, and tile the work to fit within card memory. Compare the timing with the existing GPU extension before claiming any speedup.

## What counts

A submission meets the target if matrix elements agree with the reference to 10⁻⁷ hartree on the held-out set and a 200-basis-function single point runs within 60 seconds on one H100. Partial credit goes to an exact Coulomb matrix on the GPU and to a validated speedup for the exchange step.
