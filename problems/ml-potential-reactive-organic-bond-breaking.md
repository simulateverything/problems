---
id: ml-potential-reactive-organic-bond-breaking
title: Reactive learned potential for bond breaking in organic reactions
short: A learned model that can follow bonds breaking and forming in organic reactions, trained on coupled cluster energies.
field: chemistry
tags:
- reactive potential
- bond breaking
- machine learning potential
- reaction dynamics
- organic reactions
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Reaction dynamics for organic molecules, including unexpected products, could be followed at quantum-level energies instead of being guessed from a fixed force field.
target:
- metric: Mean absolute error in reaction barrier heights and reaction energies versus CCSD(T) on held-out reaction paths of C, H, N, O molecules with up to 15 heavy atoms
  goal: ≤ 1.5 kcal/mol
- metric: Mean absolute error in forces along held-out reactive trajectories versus the same reference
  goal: ≤ 2 kcal/mol/Å
- metric: Time for one energy and force evaluation of a 30-atom reactive system, one H100 GPU
  goal: ≤ 5 ms
compute: Several CPU-months to generate coupled cluster reaction data and a few GPU-weeks to train. Coupled cluster reference paths are the main expense.
starting_points:
- name: MACE
  url: https://github.com/ACEsuit/mace
  note: Open learned potential framework that can be trained on reactive data.
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library for running reactive trajectories and locating transition states.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most learned potentials are trained on molecules near their stable shapes and fail when bonds break or form. Reactive chemistry needs the model to handle geometries that are far from equilibrium, where the electrons are most strongly changed. Coupled cluster provides reliable labels for these geometries, but only for small systems and at high cost.

The problem is to train a learned potential on coupled cluster reaction paths for organic molecules, so that it gives barrier heights and reaction energies within about 1.5 kcal/mol on held-out reactions and stays accurate along reactive trajectories. The training set must cover the reactive region, and the model must be fast enough for long simulations.

Such a model would let researchers follow reactions, including unexpected products, with energies they can trust.

## Why it matters

Mechanistic chemists want to know which products form in a reaction, not only the expected one. On day one, a team could run many reactive trajectories from a suspected intermediate and see which products appear, then test the most interesting ones with a quantum calculation.

## The benchmark

Status: **needed**.

Reference energies, forces and barrier heights come from coupled cluster calculations along reaction paths, generated before the model is frozen. A held-out set of reactions is chosen once by the benchmark keepers and kept out of training. The harness reports barrier and reaction energy errors, force errors along held-out trajectories, and the time for one evaluation of a 30-atom system on one H100 GPU.

## What exists today

Reactive learned potentials exist for some organic and combustion chemistries, and they can give reasonable barriers for reactions in their training set. Transfer to new reaction types is less reliable, and the coverage of the reactive region is often limited. Semi-empirical reactive methods are faster but less accurate.

## Where to start

Start with a small set of reactions with known paths and compute coupled cluster energies along each path. Train a model on the reactive region and measure barrier errors on held-out paths. Add reaction data where the model gives the largest force errors, and check the chemistry of the reactions it gets wrong. Test on held-out trajectories before the final run.

## What counts

A submission meets the target if held-out barrier and reaction energy errors are at or below 1.5 kcal/mol, force errors at or below 2 kcal/mol/Å, and a 30-atom evaluation takes 5 ms or less on one H100. Partial credit goes to a model that meets the target on one reaction family and to a held-out trajectory test with reference forces.
