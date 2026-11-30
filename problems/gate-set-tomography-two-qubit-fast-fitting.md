---
id: gate-set-tomography-two-qubit-fast-fitting
title: Fast gate set tomography for two-qubit gates
short: A faster fitting engine that describes how two qubits and their operations behave, from lab-style experiment data.
field: quantum-tech
tags:
- gate-set-tomography
- two-qubit-gates
- tomography
- maximum-likelihood
- characterization
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Gate descriptions could be fitted in minutes rather than hours, so a device could be re-characterized several times a day.
target:
- metric: Process fidelity error vs ground truth, 200 random simulated two-qubit gate sets with realistic noise
  goal: ≤ 0.1 %
- metric: Wall time for one full fit with 10⁶ shots, one 64-core CPU node
  goal: ≤ 10 min
- metric: Fraction of the 200 instances where the fit reaches the global optimum of the likelihood
  goal: ≥ 95 %
compute: A single fit uses one CPU node for minutes. Generating the 200 simulated gate sets takes a few CPU hours.
starting_points:
- name: Qiskit Experiments
  url: https://github.com/Qiskit-Community/qiskit-experiments
  note: Open library of characterization experiments, with tools for fitting and comparing gate data.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Calibration asks whether a gate does what it should. Gate set tomography goes further. It describes the preparations, the gates and the measurements all together, without assuming they are perfect. The result is a full model of how a set of operations behaves, including errors that simpler methods miss, such as errors that depend on the sequence of gates.

The cost is that the fit is hard. The model has many parameters, the likelihood surface has many local peaks, and the data grows quickly with the number of experiments. Current fits for two-qubit gates can take hours on a single node, and a poor starting point can send the optimizer to a wrong answer.

The task is to build a fitting engine that finds the best description of a two-qubit gate set from experiment data. It should reach the global optimum reliably and report the uncertainty of each gate's fidelity.

## Why it matters

Groups that build two-qubit gates use gate set tomography to find which errors dominate and whether a new pulse helped. A fast fit lets them compare pulse variants during a single session, rather than waiting until the next day.

## The benchmark

Status: **needed**.

The test set has 200 random two-qubit gate sets with noise models drawn from a seed the benchmark keepers hold back until the code is frozen. Each instance is simulated with 10⁶ shots spread over the standard experiment list. The harness compares the fitted process matrices with the true ones and checks whether the fit reached the best likelihood found by a long reference run. Timing is measured on one 64-core CPU node.

## What exists today

Open packages such as pyGSTi and Qiskit Experiments implement gate set tomography and related methods. They produce useful models for single-qubit and small two-qubit gate sets. Fits can be slow, and the optimizer can stall in local minima when the starting guess is poor. Few tools report a reliable check that the global optimum was reached, and no shared benchmark of many simulated gate sets is commonly used.

## Where to start

Start from a standard gate set tomography model and reproduce its fit on one simulated gate set. Profile the optimizer to see where time goes. Replace the starting guess with a linear-inversion estimate, then run a few restarts from perturbed points. Use gradients computed analytically or with automatic differentiation. Test on the 200 instances and track both error and runtime.

## What counts

The problem is met if the process fidelity error is at most 0.1 % and a full fit takes under 10 minutes on one 64-core node. Partial credit goes to fitters that meet the accuracy line on a single gate set, or that reach the global optimum in most cases but not within the time limit.
