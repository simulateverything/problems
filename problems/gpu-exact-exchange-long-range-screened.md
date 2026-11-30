---
id: gpu-exact-exchange-long-range-screened
title: Screened exact exchange on GPUs for periodic-like molecules
short: A graphics-card version of the exact exchange step for long, chain-like molecules, using screening to skip terms that do not change the answer.
field: chemistry
tags:
- gpu
- exact exchange
- screening
- integrals
- polymers
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Hybrid functional and Hartree-Fock calculations on polymers and long chain molecules could become affordable, which are currently cut down to shorter models.
target:
- metric: Maximum deviation in the exchange energy versus a trusted reference code with no screening, held-out chain molecules, same basis
  goal: ≤ 10⁻⁶ hartree
- metric: Wall time for a hybrid functional single point on a 1000-atom chain molecule, one H100 GPU
  goal: ≤ 4 h
- metric: Scaling of the wall time with chain length, measured from 200 to 1000 atoms on one H100
  goal: Close to linear, exponent ≤ 1.3
compute: A few CPU-months to build the screening and test it. Large chain calculations take hours each on one GPU.
starting_points:
- name: gpu4pyscf
  url: https://github.com/pyscf/gpu4pyscf
  note: GPU extension of PySCF that already computes exact exchange and can host a screened version.
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Trusted reference code for unscreened exchange energies on the same molecules.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Exact exchange is the part of a hybrid functional or Hartree-Fock calculation that scales worst with molecule size. For long chain molecules, most pairs of distant orbitals contribute very little, but a naive calculation still computes them, so the cost grows much faster than the number of atoms.

The problem is to write a GPU exact exchange code that skips the negligible pairs using rigorous screening bounds, so that the energy agrees with the unscreened reference to a tight tolerance and the cost grows close to linearly with chain length. The screening must be safe: it may not drop terms that are needed for the answer.

Such a code would make hybrid functional calculations on polymers, DNA-like strands and long nanotubes routine.

## Why it matters

Polymer chemists and materials researchers need electronic structure for long chains that behave differently from short models. On day one, a group could run a hybrid functional calculation on a 1000-atom polymer segment and compare it with a shorter model to see whether the model is adequate.

## The benchmark

Status: **needed**.

Reference exchange energies come from an unscreened trusted code on the same chains and basis, produced before the code is frozen. A held-out set of chain molecules of different lengths is chosen once by the benchmark keepers. The harness reports the energy difference from the reference and the time scaling from 200 to 1000 atoms on one H100 GPU.

## What exists today

Screening of exact exchange is standard in many codes, and it reduces cost for long molecules. Its efficiency depends on the bounds used, and on GPUs the memory traffic often limits the gain. Linear scaling is reached only in some codes and only with a loose threshold.

## Where to start

Start with a short chain and check that the screened energy matches the unscreened one as the threshold tightens. Measure how many pairs survive at each threshold and where the time goes. Move the screening into a GPU kernel and check the energy again. Then extend the chain length and confirm the scaling exponent.

## What counts

A submission meets the target if screened exchange energies agree with the reference to 10⁻⁶ hartree, a 1000-atom chain runs within 4 hours on one H100, and the scaling exponent is at most 1.3. Partial credit goes to a safe screening bound on short chains and to a scaling study that is checked against the unscreened reference.
