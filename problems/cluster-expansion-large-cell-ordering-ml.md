---
id: cluster-expansion-large-cell-ordering-ml
title: Machine-learned energies for ordering in large alloy supercells
short: A learned energy model for ordered alloy arrangements in large cells, so that ordering and short-range order can be studied at the size where it actually matters.
field: materials
tags:
- short-range-order
- machine-learned-potentials
- alloys
- supercells
- ordering
difficulty: 36
benchmark: needed
status: open
reviewed: false
unlocks: Short-range order, the local preference of atoms for each other, could be mapped in realistic alloy cells, which is hard with small quantum cells alone.
target:
- metric: Mean absolute error in energy against DFT for 300 blind supercells of 100 to 500 atoms, binary fcc alloys
  goal: ≤ 10 meV per atom
- metric: Measured short-range order parameter in one fcc alloy from diffuse scattering data, compared with the prediction at the stated temperature
  goal: within 20 %
- metric: Wall time to evaluate the energies of 10⁴ supercells, one H100 GPU
  goal: ≤ 2 h
compute: Training needs a few hundred DFT calculations of small cells, and evaluation needs one GPU. The large-cell checks need a few DFT calculations at 100 atoms or more.
starting_points:
- name: MACE
  url: https://github.com/ACEsuit/mace
  note: A machine-learned potential code that can be trained on small ordered cells and used on large ones.
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Provides DFT energies for the training cells and the large-cell checks.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Atoms in many alloys are not random. Pairs of unlike atoms are favoured or avoided, which changes strength, magnetism and how the alloy orders. This pattern, called short-range order, extends over a few neighbour distances, and it is usually studied in supercells of hundreds of atoms. Quantum calculations at that size are expensive, so the energy of such cells is often estimated with simple models.

This problem asks for a learned energy model that handles ordered binary alloy cells of several hundred atoms, trained on small-cell quantum data and checked on large cells. It should reproduce the energies of blind supercells and the short-range order measured by diffuse scattering for one alloy.

The difficulty is that a model trained on small cells can fail on larger ones, where the local environments are new.

## Why it matters

Alloy researchers studying how a solid solution orders need energies for large cells to predict the local pattern. On day one they would generate many large cells and compare their predicted short-range order with an experimental pattern.

## The benchmark

Status: **needed**.

Training uses DFT on small ordered cells with fixed settings. A blind set of 300 supercells of 100 to 500 atoms is generated after the code is frozen and labelled by the benchmark keepers. The short-range order check uses measured diffuse scattering data for one fcc alloy from the literature. Reference hardware is one H100 GPU for evaluation and a CPU cluster for DFT.

## What exists today

Cluster expansions and machine-learned potentials are both used to study ordering, and some studies compare them with diffuse scattering. Models trained on small cells are often tested on cells of the same size. Large-cell accuracy with a blind check is seldom reported, so the reliability of the predicted order is uncertain.

## Where to start

Train a learned model on ordered binary cells of up to 16 atoms, and check its error on 32-atom cells. Then compute a few 100-atom cells with DFT and test the error. Add some of those cells to the training set and measure the change. Compare the predicted short-range order with one measured pattern, and record the cases where the model disagrees most.

## What counts

A solution meets the target if the blind-set energy error and the short-range order agreement hold within the time limit. Partial credit goes to a model that meets the energy goal for cells of up to 200 atoms, or to one that matches the measured order parameter within 20 % at a single temperature.
