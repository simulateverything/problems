---
id: electrode-interface-active-learning-sampler
title: Active-learning sampler for electrode and electrolyte interface structures
short: An automated tool that picks the most useful atomic arrangements to compute next when building a model of a battery interface.
field: energy
tags:
- active-learning
- battery-interface
- interatomic-potential
- sampling
- dft
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Simulation teams could build reliable interface models with a small fraction of the quantum calculations that current workflows need.
target:
- metric: Energy error against DFT on 200 held-out interface configurations, including configurations with new species
  goal: ≤ 5 meV/atom
- metric: Force error against DFT on the same held-out set
  goal: ≤ 0.1 eV/Å
- metric: Total DFT single-point calculations used to reach the energy target
  goal: ≤ 3,000
- metric: Wall time for the sampler's own work per round, one 32-core CPU node
  goal: ≤ 1 hour
compute: Each round labels a few hundred configurations with DFT, which is the main cost. The sampler itself runs on a CPU node. A full build takes several weeks of DFT time on a cluster.
starting_points:
- name: ASE (Atomic Simulation Environment)
  url: https://gitlab.com/ase/ase
  note: A Python toolkit for building, manipulating and running atomistic calculations.
- name: VASP
  url: https://www.vasp.at
  note: A widely used commercial DFT code, with an open-source alternative in Quantum ESPRESSO.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

To simulate a battery interface, a model has to learn the energy of many atomic arrangements: the electrode surface, the electrolyte, and the mixed region between them. The arrangements that matter most are rare, and most random samples are redundant.

Labelling each one with a quantum calculation is the expensive step. Teams often choose the training set by hand, which takes weeks and misses configurations that appear only during long simulations.

The task is to build a sampler that runs molecular dynamics, detects configurations where the current model is uncertain, selects a small batch to label with DFT, and retrains. The final model must be accurate on fresh interface structures, including species the sampler has not seen before.

## Why it matters

Teams that build interface models use them to predict how a film forms and how ions cross the boundary. Cutting the number of quantum calculations shortens that work from months to weeks.

## The benchmark

Status: **needed**.

Reference labels are DFT energies and forces at a stated functional and settings. The benchmark keepers provide 200 held-out interface configurations, generated after the sampler is frozen and including two species not in the training pool. The harness counts DFT calls used to reach the target, and reports errors on the held-out set and the CPU time of the sampler per round on a 32-core node.

## What exists today

Active-learning schemes for interatomic potentials exist in several open codes and papers, often built around committees of models. They work well for bulk materials. Interfaces are harder because the uncertainty is spread across a thin layer and the chemistry changes with potential. Automation of the full loop for electrode and electrolyte interfaces is still uneven.

## Where to start

Set up a loop that runs molecular dynamics with a current model, measures committee disagreement, and clusters the most uncertain structures to pick a diverse batch. Label the batch with DFT, retrain, and repeat. Test on a simple metal-solvent interface first, and then add a salt. Track DFT calls against the error curve, so that the stop rule is clear.

## What counts

Meets the target if all four lines pass. Partial results earn credit for reaching the energy target within 5,000 DFT calls, or for a sampler that reaches the force target on the held-out set.
