---
id: junction-variation-collision-yield-model
title: Frequency collision yield model for fabricated chips
short: A simulator that estimates how many qubits on a real chip end up at colliding frequencies, given small differences in each junction.
field: quantum-tech
tags:
- superconducting
- fabrication
- yield
- monte carlo
- frequency collision
- process variation
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Fabrication teams could set junction tolerances and frequency plans by simulation, and see the yield impact before they make a wafer.
target:
- metric: Predicted fraction of chips with a frequency collision vs measured wafer statistics, absolute error on held-out wafers
  goal: ≤ 2 percentage points
- metric: Predicted spread of qubit frequencies vs measured spread, relative error on held-out wafers
  goal: ≤ 10%
- metric: Time for 10⁵ simulated chips, one 64-core CPU node
  goal: ≤ 10 min
compute: Sampling is cheap. Calibration needs measured wafer data, which is usually held by fabrication teams and must be shared or generated under a documented process.
starting_points:
- name: scqubits
  url: https://github.com/scqubits/scqubits
  note: Open package that turns junction and capacitance values into qubit frequencies, which the yield model can call.
- name: Qiskit Metal
  url: https://github.com/Qiskit/qiskit-metal
  note: Open tool for generating chip designs, useful for building the list of qubit and resonator frequencies.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Each qubit on a chip is set to a target frequency. The junction in that qubit is made by a process that varies slightly across the wafer, so the real frequency lands a little away from the target. If two neighbouring qubits end up too close in frequency, they interact badly and the chip is less useful. The fraction of chips that avoid these collisions is the yield.

The yield depends on the frequency plan, the size of the junction spread, and the layout of the chip. Designers usually estimate it with simple random sampling and rough assumptions about the spread. Wafer data show correlations that the simple models ignore.

The open problem is a yield model that uses measured wafer statistics, including correlation across the wafer and between neighbouring junctions. It should predict collision rates and frequency spread that match measurement on wafers it has not seen.

## Why it matters

Fabrication and design teams use yield estimates to set junction tolerances, pick frequency plans and decide how many chips to make. A model that matches real wafer data lets them test those choices in simulation first.

## The benchmark

Status: **needed**.

Reference data are frequency and junction measurements from several fabricated wafers, with the spatial layout of each junction recorded. The model is calibrated on some wafers and tested on wafers from later runs that were not used for calibration. The harness compares the predicted collision fraction and frequency spread against the measured values, and reports the runtime for 10⁵ sampled chips on a 64-core CPU node. The held-out part is a hidden set kept back by the benchmark keepers, and it is generated after the code is frozen.

## What exists today

Simple Monte Carlo yield estimates are common in the field and capture the main trend with the spread of junction area. They usually assume independent junctions and do not use the measured spatial correlations. Open collision checks for frequency plans exist, but they do not connect to wafer statistics. The gap is a tested link from measured process data to predicted yield on held-out wafers.

## Where to start

Measure or obtain the junction resistance and frequency spread on several wafers, and fit a spatial model with a few correlation lengths. Sample junction values with that correlation, compute the qubit frequencies with a circuit model, and count collisions using the target frequency plan. Compare the collision fraction against wafer data on a separate set, and check whether the correlation term is needed for the match.

## What counts

Meets the target when the collision fraction and spread lines are met on held-out wafers and the speed line is met. Partial credit is given for a model that matches the spread but not the collision rate, or for one that matches only a single wafer run.
