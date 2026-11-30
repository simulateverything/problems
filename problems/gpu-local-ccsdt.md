---
id: gpu-local-ccsdt
title: Open-source coupled cluster for 200-atom molecules, on GPUs
short: CCSD(T)-quality energies for 200-atom molecules in under an hour on one GPU node, from an open-source code.
field: chemistry
tags: [local correlation, DLPNO, CCSD(T), GPU, open source]
difficulty: 70
benchmark: draft
status: open
unlocks: Cheap gold-standard training data for machine-learned potentials, and routine coupled cluster for drug-sized and catalyst-sized molecules.
target:
  - metric: Error vs canonical CCSD(T), molecules where canonical is affordable
    goal: MAE ≤ 0.3 kcal/mol on reaction and interaction energies
  - metric: Error vs tight-threshold local reference, 100–200 atoms
    goal: MAE ≤ 0.5 kcal/mol
  - metric: Wall time, 200 atoms, def2-TZVP, one 8-GPU node
    goal: ≤ 1 hour
  - metric: Licence
    goal: OSI-approved, builds from source
compute: Development fits on one GPU. The benchmark's reference calculations need a few thousand CPU-hours.
starting_points:
  - name: PySCF
    url: https://pyscf.org
    note: Open, Python-first, with GPU DFT in GPU4PySCF. A natural base.
  - name: ByteQC
    url: https://github.com/bytedance/byteqc
    note: GPU quantum chemistry, including coupled cluster.
  - name: Local natural orbital CCSD(T)
    url: https://pubs.acs.org/doi/10.1021/acs.jctc.9b00511
    note: The LNO-CCSD(T) papers describe one route to near-linear scaling.
proposed_by: simulateverything
added: 2026-12-01
---

## The short version

Coupled cluster, CCSD(T), is the method chemists trust when they need the right answer. Its cost grows with the seventh power of molecule size: double the molecule, pay about 128 times more. That is why it has mostly stayed with small molecules.

The trick that changed this is locality. Electrons mostly interact with electrons nearby, so you can skip most of the far-away work and control the error. These "local" coupled-cluster methods made gold-standard energies possible for molecules with hundreds of atoms. The fastest implementations are mostly closed source and run on CPUs.

This problem asks for an open-source local CCSD(T) that runs on GPUs and makes a 200-atom calculation an hour's job.

## Why it matters

Machine-learned potentials are only as good as their training data, and almost all of it is DFT because coupled cluster costs too much. A cheap, open, GPU coupled-cluster code is the factory that every accurate potential, including the one in [Coupled-cluster accuracy at force-field speed](../ccsdt-mlip/), needs.

## The benchmark

Status: **draft**.

1. **Small molecules.** A set where canonical CCSD(T) is affordable. The submission's local approximation must stay within the target error.
2. **Large molecules.** Molecules of 100 to 200 atoms, with references from established local methods at very tight thresholds, cross-checked between two programs.
3. **Wall time.** The benchmark times the 200-atom set on a reference 8-GPU node.

Part of each set stays hidden, chosen and computed after a submission's code is frozen.

## What exists today

Several programs do local CCSD(T) on CPUs very well. Open-source GPU DFT is now fast and mature. Open-source GPU coupled cluster exists, mostly canonical. The combination asked for here is not yet available.

## Where to start

- Build on an open code with GPU integrals already working rather than starting from scratch.
- The (T) correction dominates the cost and is a large batch of small tensor contractions. Make that fast first.
- Domain construction and pair screening are where the accuracy is won or lost. Copy the published thresholds, then tune.

## What counts

A reproduced result meeting the whole target table. A faster-than-baseline result with the accuracy targets met but the wall-time target missed still earns points.
