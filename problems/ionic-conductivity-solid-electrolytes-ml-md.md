---
id: ionic-conductivity-solid-electrolytes-ml-md
title: Ionic conductivity of solid electrolytes from machine-learned molecular dynamics
short: A simulation method that predicts how well lithium or sodium ions move through a solid electrolyte, the key property for solid-state batteries.
field: materials
tags:
- solid-electrolytes
- ionic-conductivity
- machine-learned-potentials
- molecular-dynamics
- batteries
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Candidate solid electrolytes could be screened by ionic conductivity before a sample is made, shortening the search for batteries that do not use liquid electrolytes.
target:
- metric: Ionic conductivity at 300 K for five known solid electrolytes, against measured values, within a factor
  goal: within a factor of 3
- metric: Activation energy of ionic conduction for the same five materials, against measured values
  goal: ≤ 0.1 eV
- metric: Wall time for one conductivity estimate at a single temperature in a 10³-atom cell, one H100 GPU
  goal: ≤ 72 h
compute: Long molecular dynamics runs at several temperatures, each on one GPU for days, plus the cost of training the potential from DFT data.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Runs the long molecular dynamics runs and the conductivity analysis.
- name: MACE
  url: https://github.com/ACEsuit/mace
  note: A machine-learned potential code used to train the potential on DFT data.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Solid-state batteries replace the liquid electrolyte with a solid that carries lithium or sodium ions. The solid must conduct ions well at room temperature, and it must not conduct electrons. Ionic conductivity is measured on pressed samples, but simulations could guide the search before any sample is made. Simulated conductivity is hard to match to experiment, because the ions move in rare, correlated jumps, and grain boundaries and defects are often missing from the model.

This problem asks for a method that takes a machine-learned potential for a solid electrolyte and predicts its ionic conductivity at room temperature, by long molecular dynamics and correct analysis. The method should match measured conductivities for five known materials within a factor, and reproduce their activation energies.

The difficulty is the time scale. Room-temperature conduction is slow, so the simulation must be long, and the potential must be accurate for the jumps that carry the current.

## Why it matters

Battery researchers screening solid electrolytes need to rank candidates by conductivity before making samples. On day one they would simulate the conductivity of a new composition and decide whether to synthesise it.

## The benchmark

Status: **needed**.

Measured ionic conductivities and activation energies for five known solid electrolytes from the literature are the external reference, with the same analysis protocol for all. A held-out set of two materials is kept by the benchmark keepers and revealed after the method is frozen. Potentials are trained on DFT with fixed settings. Reference hardware is one H100 GPU.

## What exists today

Molecular dynamics of ion conduction in solid electrolytes has been reported for many materials, and machine-learned potentials have been used for several. Agreement with measurement is often qualitative, and the role of grain boundaries and defects is usually left out. A benchmarked method with a held-out material set is not yet standard.

## Where to start

Pick one well-studied electrolyte with a measured conductivity. Train a potential on DFT data for the crystal and its disordered states, and check its error. Run molecular dynamics at three high temperatures, and extract the conductivity and activation energy from the mean squared displacement. Extrapolate to room temperature, and compare with the measurement. Then repeat for the other materials.

## What counts

A solution meets the target if the conductivity and activation-energy goals hold on the held-out materials within the time limit. Partial credit goes to a method that reproduces the conductivity of one electrolyte within a factor of 3.
