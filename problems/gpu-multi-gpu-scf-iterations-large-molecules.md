---
id: gpu-multi-gpu-scf-iterations-large-molecules
title: Multi-GPU self-consistent field for molecules of 500 atoms
short: A way to split the self-consistent field iterations of a large molecule across several graphics cards, with results that match the single-card calculation.
field: chemistry
tags:
- gpu
- multi-gpu
- self-consistent field
- hartree-fock
- parallel computing
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Quantum calculations on proteins fragments and nanoparticles with 500 atoms could be run in a day on a small GPU node, instead of waiting on a cluster queue.
target:
- metric: Maximum deviation in converged total energy versus a trusted single-GPU or CPU reference, on held-out molecules of 100 to 500 atoms, same basis
  goal: ≤ 10⁻⁵ hartree
- metric: Wall time for a Hartree-Fock single point on a 500-atom molecule with a 3000-basis-function set, one node of four H100 GPUs
  goal: ≤ 12 h
- metric: Parallel efficiency going from one to four GPUs on the same 500-atom case, same node
  goal: ≥ 70%
compute: A few CPU-months to build and test the parallel code. Large validation runs take hours each on a four-GPU node, and many are needed.
starting_points:
- name: gpu4pyscf
  url: https://github.com/pyscf/gpu4pyscf
  note: GPU extension of PySCF that is the natural base for a multi-GPU version.
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Trusted CPU reference code for energies and matrices on the same molecules.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A self-consistent field calculation repeats the same heavy steps until the electron density stops changing. For molecules of several hundred atoms, a single graphics card runs out of memory or takes too long. Splitting the integrals and the matrix builds across several cards can help, but it has to be done so that the iterations still converge to the same answer as a single-card run.

The problem is to write a multi-GPU self-consistent field code that distributes the integral work and the matrix algebra across one node of four cards, and that reproduces single-card and CPU energies on held-out molecules. The code must handle memory limits without losing accuracy, and it must scale well enough to justify the extra hardware.

Such a code would make Hartree-Fock on protein fragments and nanoparticles a routine overnight job.

## Why it matters

Structural and biophysical chemists use these calculations to study how a binding site or a surface reacts with a small molecule. On day one, a group could compute the electronic structure of a 500-atom active site model overnight, rather than trimming the model down.

## The benchmark

Status: **needed**.

Reference energies come from single-GPU and CPU runs of the same molecules and basis, produced before the code is frozen. A held-out set of molecules from 100 to 500 atoms is chosen once by the benchmark keepers. The harness reports the energy difference from the reference, the wall time of a 500-atom single point on one four-GPU node, and the parallel efficiency from one to four cards.

## What exists today

Single-GPU self-consistent field codes can handle molecules of a few hundred atoms with moderate basis sets. Multi-GPU versions exist in a few codes, but their scaling is often limited by the matrix algebra or by communication. Large calculations are more often run on CPU clusters, which are slower per dollar.

## Where to start

Start by parallelizing only the integral build across the four cards and check energies against the single-card run on a 100-atom molecule. Add distribution of the density matrix and the diagonalization step next, and time each step. Look for communication that dominates, and reduce it by moving work into larger blocks. Test convergence behaviour, since different splits can change the number of iterations.

## What counts

A submission meets the target if energies agree to 10⁻⁵ hartree, a 500-atom single point runs within 12 hours on one four-GPU node, and efficiency from one to four cards is at least 70%. Partial credit goes to a correct multi-GPU integral build and to a scaling study on molecules of at least 200 atoms.
