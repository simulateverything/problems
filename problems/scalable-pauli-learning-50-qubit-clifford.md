---
id: scalable-pauli-learning-50-qubit-clifford
title: Learning Pauli error rates for 50-qubit Clifford circuits
short: A method that estimates the noise of a large, structured quantum circuit without modelling every qubit at once.
field: quantum-tech
tags:
- pauli-noise
- clifford-circuits
- error-learning
- scalable-methods
- benchmarking
difficulty: 78
benchmark: needed
status: open
reviewed: false
unlocks: Teams could predict the failure rate of a large circuit before running it, and see which parts of the circuit to change.
target:
- metric: Absolute error in predicted circuit fidelity vs exact noisy simulation, 50-qubit noisy Clifford circuits of depth up to 20
  goal: ≤ 1 %
- metric: Number of circuit executions needed, vs full cycle benchmarking on the same circuits
  goal: ≤ 20 % of baseline
- metric: Analysis wall time, one 64-core CPU node
  goal: ≤ 1 h
compute: Exact reference simulation for the 50-qubit test circuits uses a stabilizer simulator on one CPU node for hours. The analysis itself needs a few hours on one node.
starting_points:
- name: Stim
  url: https://github.com/quantumlib/Stim
  note: Fast open simulator for noisy stabilizer circuits, used to generate exact reference results for large Clifford circuits.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Noise in a quantum circuit is the sum of many small failures. For a few qubits, each failure rate can be measured and the total predicted from them. For fifty qubits, the number of possible failure rates is far too large to measure one by one, and the experiments needed to measure them all would take far longer than a calibration cycle.

The key difficulty is that noise is not independent across the circuit. Errors on neighbouring qubits interact, and a model that ignores this can be badly wrong. Models that include the interactions must be kept small enough to learn and to evaluate.

The task is to learn a Pauli noise model for large Clifford circuits that predicts the fidelity of new circuits. It should use few experiments, capture the most important correlated errors and give a bound on its own error.

## Why it matters

Teams that run large circuits, such as error-correction tests, need to know how much noise to expect and where it comes from. A predictive model lets them compare circuit designs on a computer and run only the most promising versions on hardware.

## The benchmark

Status: **needed**.

The test set has 50-qubit Clifford circuits with depth up to 20, each with a noise model drawn from a random seed held back by the benchmark keepers until the code is frozen. Exact noisy fidelities are computed with a stabilizer simulator. The harness compares each predicted fidelity with the exact value and counts the circuit executions used. Timing is measured on one 64-core CPU node.

## What exists today

Cycle benchmarking and related protocols can estimate average error per layer for small systems, and open tools exist for sparse Pauli learning on a few qubits. Methods that scale to tens of qubits typically assume that errors are local or that correlations are short-range. Their predictions degrade when those assumptions fail, and there is no widely used shared benchmark at 50 qubits.

## Where to start

Reproduce cycle-benchmarking results on a 10-qubit simulated circuit and confirm the baseline. Add a model in which correlated errors are kept only between qubits that are close on the device layout. Learn the model's parameters from a small set of random circuits. Test on the 50-qubit set, reporting fidelity error and executions used. Repeat with a larger correlation range to see how the error changes.

## What counts

The problem is met if the absolute fidelity error is at most 1 % for depth-20 circuits and the method needs at most 20 % of the executions of full cycle benchmarking. Partial credit goes to methods that meet the accuracy line for shallow circuits, or that give a reliable error bound even when they miss the target.
