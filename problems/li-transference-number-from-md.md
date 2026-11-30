---
id: li-transference-number-from-md
title: Lithium transference number from correlated ion motion in electrolytes
short: A method that computes what share of the current in a liquid electrolyte is carried by lithium ions, from simulated motion.
field: energy
tags:
- transference-number
- electrolyte
- ion-correlation
- molecular-dynamics
- transport
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Electrolyte designers could check the lithium share of current before measuring it in the lab, which is slow and error-prone.
target:
- metric: Lithium transference number against measured values on 20 held-out electrolytes, mean absolute error
  goal: ≤ 0.05
- metric: Correlation of predicted and measured values across the held-out set
  goal: ≥ 0.8
- metric: Wall time for one electrolyte with a 3,000-atom box and 20 ns of dynamics, one H100 GPU with a machine-learned potential
  goal: ≤ 24 hours
compute: The method needs long simulations with a fast potential, typically tens of nanoseconds per system, plus repeated runs to estimate error bars.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Supports the transport analysis and the potentials needed for long runs.
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: A GPU molecular dynamics library that can run long constant-temperature simulations.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a battery, the current in the electrolyte is carried by both lithium and the anions that come with the salt. The share carried by lithium is called the transference number. A high share means less concentration build-up inside the cell and faster charging.

The number is hard to get from simulation. Ions move together in clusters, and the correlations between their motions decide the answer. Simple estimates ignore these correlations and can be wrong by a large amount, while full calculations need very long runs.

The task is to build a method that takes the simulated motion of all ions in an electrolyte, includes the correlations correctly, and returns the lithium transference number with honest error bars, using a run time that fits a design loop.

## Why it matters

Electrolyte chemists use the transference number to choose salts and solvents, since it sets how much the lithium concentration changes during charge. A fast estimate lets them compare many mixtures early.

## The benchmark

Status: **needed**.

Reference values are measured transference numbers for liquid electrolytes at a stated temperature, from published work. Twenty electrolytes are held out by the benchmark keepers, with values measured for the benchmark and private until scoring. The harness runs each system with a fixed machine-learned potential supplied by the team, or with a stated reference potential, and reports the value with its error bar.

## What exists today

Methods based on the Nernst-Einstein approximation are quick but ignore ion correlations, so they often overestimate or underestimate the lithium share. Full correlation analysis from molecular dynamics has been done for a few electrolytes, but at high computing cost and with large error bars. Few open workflows apply it across many salts.

## Where to start

Compute ion velocity autocorrelations and the cross-correlation terms for one salt and solvent, and check the convergence against run length. Compare with the Nernst-Einstein estimate to see where correlations matter. Then automate the analysis for many systems, and use block averaging for the error bars. Use a machine-learned potential from problem 1 as an input if available.

## What counts

Meets the target if all three lines pass on the held-out set. Partial results earn credit for a method that meets the error line on at least half the held-out electrolytes, or for a workflow that runs within the time line on the stated hardware.
