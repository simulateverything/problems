---
id: transmon-layout-frequency-surrogate
title: Fast surrogate for transmon frequencies from chip layout
short: A learned model that predicts a qubit's frequency straight from its chip drawing, without a full electromagnetic run for each design.
field: quantum-tech
tags:
- superconducting
- transmon
- surrogate
- machine learning
- chip design
- qubit frequency
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Chip designers could screen thousands of layouts in an afternoon and send only the best few to slow electromagnetic solvers.
target:
- metric: Qubit frequency error vs full electromagnetic simulation, mean absolute error on held-out layouts
  goal: ≤ 20 MHz
- metric: Qubit frequency error vs full electromagnetic simulation, 95th percentile on held-out layouts
  goal: ≤ 60 MHz
- metric: Time per layout prediction, one 16-core CPU node
  goal: ≤ 1 s
compute: Training needs a few thousand full electromagnetic simulations of small transmon layouts, which is a few hundred GPU-hours. Inference should run on a laptop.
starting_points:
- name: scqubits
  url: https://github.com/scqubits/scqubits
  note: Open Python package for computing transmon spectra from circuit parameters, a good reference for the target side.
- name: Qiskit Metal
  url: https://github.com/Qiskit/qiskit-metal
  note: Open tool for generating superconducting chip layouts that can feed a simulation pipeline.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A transmon is the most common type of superconducting qubit. It is a tiny circuit built from a capacitor and a Josephson junction, a device that acts like a non-linear inductor. Its frequency, the energy gap that the qubit uses, depends on the shape of the metal on the chip and on the junction size. Getting that frequency right before a chip is built matters, because a qubit that sits even slightly off its target frequency can collide with its neighbours.

The usual way to predict the frequency is to run a full electromagnetic simulation of the layout. That is accurate but slow, and it has to be repeated for every design change. Simple circuit formulas are fast but miss the effects of the wiring and the nearby metal.

The open problem is a model that learns the mapping from layout geometry to qubit frequency. It must be fast enough to screen many designs and accurate enough that a designer can trust its ranking. The model should be trained on electromagnetic results and then checked on layouts it has never seen.

## Why it matters

Chip design teams and groups building small processors use frequency estimates on every layout revision. A fast, reliable estimate lets them pick qubit positions and junction sizes before they order a fabrication run. Each fabrication run is costly, so better early screening saves months.

## The benchmark

Status: **needed**.

Reference frequencies come from converged full electromagnetic simulations of transmon layouts, using a well-known open solver or a commercial one run under documented settings. The training set uses one family of layouts. The held-out set is a separate family of layouts with different qubit spacing, pad shapes and resonator lengths, generated after the model code is frozen. The harness reports mean absolute error and the 95th percentile of the error, and the time per prediction on a 16-core CPU node.

## What exists today

Circuit-level tools such as scqubits compute the spectrum of a transmon exactly once its circuit parameters are known, but they do not turn a chip drawing into those parameters. Full electromagnetic workflows give reliable answers but take minutes to hours per layout. Learned models for this step exist in research papers, but few are open, tested on new layout families, or packaged for general use. The honest status is that screening with a rough formula is fast, and screening with the full solver is accurate, and the middle ground is not yet well covered.

## Where to start

Generate a training set of a few thousand small layouts with a parametric generator, and solve each with a converged electromagnetic solver to get the capacitance matrix and the resulting frequency. Use the circuit model in scqubits to turn capacitance and junction energy into a frequency, so that the learned part only has to predict the capacitance. Try a graph neural network that reads the layout as a set of metal pieces, and compare it with a simple gradient-boosted tree on hand-made geometric features. Keep the held-out family strictly separate from the training family.

## What counts

Meets the target when all three lines are met on the held-out set. Partial credit is given for a model that meets the mean error line on the training family only, or that meets the error lines but runs in more than one second per layout.
