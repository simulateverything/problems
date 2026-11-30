---
id: ccsdt-mlip
title: Coupled-cluster accuracy at force-field speed
short: A machine-learned interatomic potential as accurate as CCSD(T) for organic molecules and as fast as a classical force field.
field: chemistry
tags: [MLIP, CCSD(T), molecular dynamics, GPU kernels]
difficulty: 80
benchmark: draft
status: open
unlocks: Drug design, electrolytes, polymers, and any simulation of organic matter that today trusts a force field because it has to.
target:
  - metric: Relative conformer and reaction energies vs CCSD(T)/CBS
    goal: MAE ≤ 0.5 kcal/mol
  - metric: Non-covalent interaction energies vs CCSD(T)/CBS
    goal: MAE ≤ 0.2 kcal/mol
  - metric: Speed, 100,000-atom solvated system, one H100-class GPU
    goal: ≥ 10⁷ atom-steps per second
  - metric: Stability, 10 ns NVT of liquid water and a solvated protein
    goal: No unphysical events
compute: Reference data is the expensive part, roughly 10⁵ to 10⁶ coupled-cluster single points. Training and kernel work is hundreds of GPU-hours.
starting_points:
  - name: ANI-1ccx
    url: https://www.nature.com/articles/s41467-019-10827-4
    note: Transfer learning from DFT to CCSD(T) data. Proof that the idea works.
  - name: MACE-OFF
    url: https://github.com/ACEsuit/mace
    note: Accurate organic force field trained on DFT. Strong architecture, not yet fast.
  - name: AIMNet2
    url: https://github.com/isayevlab/aimnetcentral
    note: Fast and broad, with charges and long-range terms.
  - name: OpenMM
    url: https://openmm.org
    note: The obvious host for a production-speed GPU potential.
proposed_by: simulateverything
added: 2026-12-01
---

## The short version

To simulate how a drug binds, how a battery electrolyte breaks down, or how a protein folds, you need the forces between atoms, recomputed billions of times. The most trusted way to get those forces is a quantum-chemistry method called coupled cluster, CCSD(T). Chemists call it the gold standard. It is also so expensive that one energy for a mid-sized molecule can take hours.

Classical force fields are about a million times faster. They are springs and charges fitted by hand, and they are often wrong in exactly the cases you care about. Machine-learned interatomic potentials sit in between: trained on quantum data, they can be both fast and accurate. Today the best ones are trained mostly on DFT, a cheaper and less accurate theory, and the most accurate ones are still orders of magnitude slower than force fields.

This problem asks for both at once: gold-standard accuracy at force-field speed.

## Why it matters

Molecular dynamics is one of the most used tools in science, and most of it runs on classical force fields because nothing better is affordable. A potential that is coupled-cluster accurate and force-field fast would quietly upgrade a large share of computational chemistry and biology overnight.

## The benchmark

The benchmark has two parts.

1. **Accuracy.** A public development set and a blind set of CCSD(T)/CBS energies and forces for molecules made of H, C, N, O, F, P, S and Cl, neutral and charged, closed shell. The blind set is computed after a submission's code and weights are frozen, from molecules no one has seen.
2. **Speed and stability.** A fixed set of OpenMM-style simulations, run on reference hardware: throughput on a 100,000-atom solvated system, and 10 ns runs that must not blow up, fold into nonsense, or drift in energy.

Status: **draft**. The protocol is written below; the reference data and harness still need to be built. Building them is a contribution in its own right.

## What exists today

Several potentials have been fine-tuned on coupled-cluster data and show that the accuracy is reachable for small molecules. Separately, equivariant architectures are accurate but heavy, and lean architectures are fast but less accurate. Nobody has published one model that meets the accuracy and the speed targets above at the same time, on the same hardware.

## Where to start

- **Data first.** Local coupled cluster (DLPNO or LNO) makes CCSD(T)-quality labels affordable for larger molecules. Δ-learning on top of DFT labels cuts the number needed.
- **Distill.** Train a large, accurate teacher, then distill into a small student designed for speed.
- **Write the kernels.** At this speed target, the bottleneck is memory traffic, not FLOPs. Fused neighbour-list and message-passing kernels matter more than the architecture paper.
- **Long range.** Charged and polar systems need explicit electrostatics; a short cutoff alone will not reach 0.2 kcal/mol on interaction energies.

## What counts

A reproduced result that meets every line of the target table on the blind set. A result that beats the best previous submission on the main metrics without meeting the target still earns points and goes on the board.
