---
id: learned-wannier-hamiltonian-emulator
title: A learned emulator for Wannier tight-binding Hamiltonians
short: A trained model that predicts the tight-binding Hamiltonian of a correlated material from its structure, in place of a full band calculation.
field: quantum-matter
tags:
- wannier functions
- tight-binding
- machine learning
- emulator
- band structure
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Searches over many candidate structures could get model Hamiltonians in seconds, and send only the best to full calculations.
target:
- metric: Band energies on a dense k-grid vs full Wannier construction, held-out structures, max error over the bands near the Fermi level
  goal: ≤ 20 meV
- metric: Fermi surface area vs full Wannier construction, held-out structures, relative error
  goal: ≤ 3 %
- metric: Time to predict Hamiltonians for 1,000 structures, one H100 GPU
  goal: ≤ 10 min
compute: Training data from many full electronic structure and Wannier calculations, which is the costly part. Prediction is cheap.
starting_points:
- name: Wannier90
  url: https://wannier.org
  note: The standard open code that builds the Wannier Hamiltonians used as reference and training data.
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Open electronic structure code that supplies the starting bands.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A tight-binding Hamiltonian is a compact description of a material's electron bands, built from Wannier functions. Making one needs a full electronic structure calculation and a fitting step, which takes hours per material. Screening many structures this way is slow.

A learned model could predict the Hamiltonian from the structure, after training on many materials. This would give bands and Fermi surfaces quickly. The model must be accurate on structures it has not seen, and near the Fermi level, where the physics matters most.

The task is an emulator that predicts Wannier tight-binding Hamiltonians for a class of correlated materials, tested on held-out structures. It should report the errors that matter for the Fermi level and the Fermi surface.

## Why it matters

Materials researchers who screen compounds for correlated or topological behaviour need model bands for many candidates. An accurate emulator lets them narrow the list before running full calculations.

## The benchmark

Status: **needed**.

Reference data come from full Wannier constructions for held-out structures, chosen after the emulator is frozen, including some with unusual bonding. The benchmark compares band energies on a dense grid and the Fermi surface area with those references. The harness reports the band error near the Fermi level, the Fermi surface error, and the prediction time for 1,000 structures on one reference GPU.

## What exists today

Machine-learned band and Hamiltonian models exist for some classes of materials, with good accuracy inside those classes. Their behaviour for correlated and strongly hybridised bands is less reliable, and errors are often given only for the bulk of the bands.

## Where to start

- Build Wannier Hamiltonians for a family of simple compounds, and train a basic model on the hopping parameters.
- Test on held-out compounds, and check the bands near the Fermi level.
- Add structures with unusual bonding, and report the error there.
- Compare the Fermi surface area on the held-out set.

## What counts

Meeting the band and Fermi surface targets on held-out structures earns full credit. A model that matches the bands for one compound family, with honest errors outside it, earns partial credit.
