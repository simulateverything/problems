---
id: liquid-electrolyte-conductivity-potential
title: Machine-learned potential for liquid battery electrolyte conductivity
short: A fast, accurate force model that predicts how easily lithium ions move through a liquid battery electrolyte.
field: energy
tags:
- battery
- electrolyte
- machine-learning-potential
- molecular-dynamics
- ionic-conductivity
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Electrolyte chemists could screen hundreds of solvent and salt mixtures on a workstation before making any cell.
target:
- metric: Ionic conductivity at 298 K, mean absolute error against measured values on 30 held-out electrolytes
  goal: ≤ 1 mS/cm
- metric: Energy error against the reference DFT functional on held-out liquid configurations
  goal: ≤ 2 meV/atom
- metric: Wall time for 10 ns of a 5,000-atom electrolyte box, one H100 GPU
  goal: ≤ 12 hours
- metric: Licence and build
  goal: OSI-approved licence, builds from source
compute: Training needs a few thousand DFT single-point calculations on small clusters and periodic cells, which takes weeks on a CPU cluster. Production molecular dynamics then runs on one GPU node.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: The standard open molecular dynamics engine, with machine-learning potential interfaces.
- name: DeePMD-kit
  url: https://github.com/deepmodeling/deepmd-kit
  note: A mature toolkit for training and running deep neural network potentials.
- name: MACE
  url: https://github.com/ACEsuit/mace
  note: An open equivariant message-passing potential code with a strong accuracy record.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A battery electrolyte is a liquid of solvent molecules and dissolved salt. How fast lithium ions move through it sets how fast a battery can charge. Engineers want to predict this number from the atoms alone, so they can try many mixtures without building each cell.

The hard part is the forces between atoms. Simple classical force fields miss the effects of charge transfer and polarization, so their conductivity can be far off. Quantum calculations get the forces right but are too slow to run for long enough to see ions move.

The task is to build a machine-learned potential, trained on quantum reference data, that is accurate enough to reproduce measured conductivity across different salts and solvents. It must also be fast enough to run nanosecond simulations on a single GPU.

## Why it matters

Battery developers use ionic conductivity to rank electrolyte formulations. A trusted model lets them test many mixtures on a desk workstation and send only the best few to the laboratory.

## The benchmark

Status: **needed**.

Reference data are DFT energies and forces computed with a stated functional and settings, on configurations the benchmark keepers provide. Conductivity values are measured experimental data for liquid electrolytes at 298 K. A set of 30 electrolytes is held out: the measurements were made for the benchmark and stay private until scoring. Conductivity is computed from the Green-Kubo relation over runs of at least 10 ns, with a finite-size correction. The harness reports the mean absolute error on the blind set, the energy error on held-out DFT configurations, and time per nanosecond on the stated GPU.

## What exists today

Classical force fields used in LAMMPS and OpenMM give useful trends, but they often miss absolute conductivity by a large factor because they lack polarization and charge transfer. Several published machine-learned potentials for liquid electrolytes reach DFT-level energy errors. Few have been tested against measured conductivity across many salts and solvents. Full ab initio molecular dynamics is accurate but too slow for screening.

## Where to start

Begin with DFT configurations of one solvent and one salt, sampled from short ab initio runs. Train an equivariant or deep-learning potential with DeePMD-kit or MACE, then run constant-temperature molecular dynamics at several temperatures. Add long-range or charge-aware terms if the ions are poorly described. Use active learning: run dynamics, find configurations where a committee of models disagrees, label them with DFT, and retrain. Check conductivity on a few salts before scoring.

## What counts

Meets the target if all three accuracy and speed lines pass on the blind set. Partial results earn credit for a potential that passes the energy-error line on held-out configurations, and for conductivity within 3 mS/cm on at least half of the blind electrolytes.
