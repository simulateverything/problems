---
id: universal-mlip-periodic-table
title: A universal machine-learned potential for most of the periodic table
short: One model that describes many elements and their compounds, so a user does not need a new potential for each new material.
field: materials
tags:
- universal-potential
- machine-learned-potentials
- multi-fidelity
- periodic-table
- transferability
difficulty: 90
benchmark: needed
status: open
reviewed: false
unlocks: A new material could be simulated on the first day it is proposed, using one model that is reliable across most elements, instead of waiting months for a custom potential.
target:
- metric: Mean absolute energy error against DFT, blind set of 10,000 crystals and surfaces across 70 or more elements, averaged over compound families
  goal: ≤ 20 meV per atom
- metric: Share of blind-set compounds whose predicted most stable phase matches the DFT ground state
  goal: ≥ 90 %
- metric: Mean relative error in lattice constants of 100 common crystals against measured values
  goal: ≤ 1.5 %
- metric: Wall time for a 10⁵-atom molecular dynamics run for 10⁶ steps, one H100 GPU
  goal: ≤ 72 h
compute: Very large. Training needs many thousands of GPU-hours, and building a broad reference set from scratch needs millions of CPU-hours. Realistic only by reusing public reference data and adding a modest new set.
starting_points:
- name: Materials Project
  url: https://materialsproject.org
  note: A large public database of DFT structures and energies for training and checking.
- name: MACE
  url: https://github.com/ACEsuit/mace
  note: A training code used for several published universal models.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Models trained across many elements now exist, and they give useful results for many materials. Their accuracy is uneven, though. Errors are usually larger for unusual compounds, surfaces and mixed chemistries than for common bulk crystals, and the models inherit the errors of the reference quantum method. A model that a user can trust without checking each case is still out of reach.

This problem asks for one machine-learned potential that reaches consistent accuracy across the main families of compounds: metals, oxides, sulphides and surface structures. It should combine reference data of different cost and quality, so that cheap data widen coverage and accurate data fix the worst errors. Its performance is judged family by family, not only on average.

The difficulty is balancing these sources so that improving one family does not quietly degrade another.

## Why it matters

Labs that screen many compounds, from battery cathodes to alloy families, need one model whose assumptions do not change from element to element. On day one they would use it to pre-screen structures and choose which ones to study with DFT.

## The benchmark

Status: **needed**.

Reference labels come from DFT with one common functional, taken from public databases such as the Materials Project, plus a subset recomputed with a more accurate method for a few hundred compounds. The blind set of 10,000 crystals and surfaces is generated after the code is frozen and labelled by the benchmark keepers. Measured lattice constants for 100 common crystals are a second check. Reference hardware is one H100 GPU for the model, and a multi-GPU node for training.

## What exists today

Several universal machine-learned models trained on public materials databases have been released and are used widely. They give useful results across many elements, but their errors on unusual compounds and surfaces are larger than on common bulk crystals. Multi-fidelity training and family-by-family benchmarks are active areas, and none yet meets the target across the whole table.

## Where to start

Start with one existing dataset, a few families of elements, and a clear per-family error table. Train a baseline, then add a second data source with a fidelity flag. Measure which families get worse as data are added. Introduce a more accurate reference set for a subset of compounds, and test whether it fixes the largest errors. Keep a fixed split for each family, and never add test structures to training.

## What counts

A solution meets the target if the energy, phase-match, lattice-constant and timing goals all hold on the blind set. Partial credit goes to a universal model that meets the energy goal for metals and oxides only, or to one that meets the phase-match goal for a subset of families.
