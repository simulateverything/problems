---
id: gpu-coupled-cluster-triples-kernel-validated
title: GPU kernel for perturbative triples with a stated tolerance
short: A graphics-card version of the most expensive step in a standard coupled cluster energy, checked against trusted reference values.
field: chemistry
tags:
- gpu
- coupled cluster
- perturbative triples
- tensor contraction
- quantum chemistry
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Coupled cluster energies with the triples correction could be obtained for medium molecules on one GPU, which is currently a multi-day CPU job.
target:
- metric: Maximum deviation in the (T) correction versus a trusted CPU reference code, same orbitals and basis, held-out molecules
  goal: ≤ 10⁻⁶ hartree
- metric: Wall time for a (T) correction on a 25-heavy-atom molecule with a triple-zeta basis, one H100 GPU
  goal: ≤ 2 h
- metric: Speedup over the same step on one 32-core CPU node with the reference code
  goal: ≥ 15 times faster
compute: A few CPU-months to write, tune and test the kernel. Each validation molecule takes hours on one GPU and a day on the CPU reference.
starting_points:
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code with coupled cluster and perturbative triples on the CPU, the reference for every number.
- name: Psi4
  url: https://github.com/psi4/psi4
  note: Open code with a second independent triples implementation, useful for cross-checking.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The perturbative triples correction, written (T), is the step in coupled cluster theory that gives most of the accuracy for chemical energies beyond the basic coupled cluster calculation. It is also the most expensive step for molecules of more than a few heavy atoms, and it is dominated by large tensor contractions.

The problem is to write a GPU kernel for this correction that matches a trusted CPU code to a tight tolerance on held-out molecules, and that runs on one graphics card in hours rather than days. The kernel must manage memory for the large intermediate tensors and must not lose precision in the sums.

A fast and checked (T) kernel would let chemists use the standard accurate energy on molecules that are now too large for it.

## Why it matters

Chemists building reference energies for other methods need coupled cluster with triples for medium molecules. On day one, a group could produce a set of reference energies for twenty molecules in a day, rather than a month.

## The benchmark

Status: **needed**.

Reference values come from the CPU perturbative triples in a trusted code on the same orbitals and basis, generated before the kernel is frozen. A held-out set of molecules is chosen once by the benchmark keepers. The harness compares the correction with the reference and times a 25-heavy-atom case on one H100 and the reference on one 32-core CPU node.

## What exists today

GPU coupled cluster and triples implementations exist in a few codes, and they are much faster than CPU versions for the largest contractions. Their agreement with CPU references is usually good, but tolerance and memory use vary. Many codes still run the triples step on CPU because of the memory demands of the intermediate tensors.

## Where to start

Start with a small molecule and match the CPU correction to 10⁻⁶ hartree. Tile the largest contraction to fit card memory and profile the kernel to find the slowest term. Test in double precision first, then check whether mixed precision for some terms keeps the tolerance. Record the error on each molecule to show the result is not just lucky on one case.

## What counts

A submission meets the target if held-out (T) corrections agree to 10⁻⁶ hartree and a 25-heavy-atom case runs in under 2 hours on one H100. Partial credit goes to an exact kernel for small molecules and to a validated speedup on the largest contraction.
