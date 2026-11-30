---
id: ion-hydration-free-energy-polarisable
title: Hydration free energies of ions with polarisable force fields
short: Predicts the energy of dissolving charged ions in water, a hard case for simple models, using force fields that let the water respond to the charge.
field: chemistry
tags:
- ion-solvation
- polarisable
- force-field
- hydration
- electrolytes
difficulty: 74
benchmark: needed
status: open
reviewed: false
unlocks: Electrolyte and battery researchers could predict ion solvation and transfer energies for new salts and solvents, without fitting the model to each one.
target:
- metric: Mean absolute error of single-ion hydration free energies vs measured values, held-out ions
  goal: ≤ 3 kcal/mol
- metric: Mean absolute error of salt solvation free energies vs measured values, held-out salts in water
  goal: ≤ 2 kcal/mol
- metric: Wall time for one ion solvation free energy, one H100 GPU
  goal: ≤ 1 day
compute: Each ion needs a long explicit-water simulation with a polarisable model and free energy sampling. Several days per ion is a realistic scale for a careful study.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: Open-source toolkit that supports polarisable force fields for ion simulations.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Ions dissolve in water because water molecules surround and stabilise them. The energy of that process is large, and it decides which salts dissolve and how batteries and electrolytes behave. Simple fixed-charge models get it wrong, because they cannot let the water respond to the charge.

Polarisable models can respond, but they must be fitted, and single-ion energies cannot be measured directly. Only the sum of cation and anion energies is measured, so splitting it between the two needs a convention.

The task is to build a polarisable model and workflow that predicts ion hydration energies, with the convention stated and error tested on ions held out from fitting.

## Why it matters

Electrolyte chemists and battery researchers would use it on day one to screen salts and solvent mixtures for solubility and conduction. Analytical chemists use the same energies to understand ion behaviour in water.

## The benchmark

Status: **needed**.

Reference data are measured hydration free energies for ions and salts from published thermochemistry compilations, with the convention for splitting salt values recorded. The benchmark keepers hold out ions not used in fitting. The harness reports ion and salt errors and the run time on one H100 GPU.

## What exists today

Polarisable force fields for ions in water exist, and some reproduce hydration energies well for common ions. Fits are often made to a few ions and do not transfer to new ones, and the single-ion split convention is a known source of disagreement. Few open workflows test held-out ions systematically.

## Where to start

Begin with the alkali and halide ions, where measured data are dense. Fit a polarisable model on a subset and test on the rest. Record the convention used to split salt energies into single-ion values. Then add salts and test on held-out ones. Keep the fitting data and the test ions in separate files, under version control.

## What counts

Meets the target if the single-ion and salt lines both hold on held-out ions and salts. Partial credit goes to a model that meets the salt line for a stated group of ions, with the group named.
