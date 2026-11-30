---
id: many-body-hamiltonian-learning-100-qubit-quench
title: Learning a 100-qubit many-body Hamiltonian from quench data
short: A method that recovers the full interaction pattern of a 100-qubit system from measurements taken while it evolves.
field: quantum-tech
tags:
- hamiltonian-learning
- many-body
- quench
- scalable-methods
- couplings
difficulty: 88
benchmark: needed
status: open
reviewed: false
unlocks: Quantum simulators could be checked against their intended model at full size, not only in small test patches.
target:
- metric: Relative error in recovered couplings above 10 % of the largest coupling, 100-qubit simulated quench data with 2 % readout error
  goal: ≤ 5 %
- metric: Fraction of hidden 100-qubit test systems where the interaction graph is recovered exactly
  goal: ≥ 90 %
- metric: Wall time for one full learning run, one H100 GPU
  goal: ≤ 2 h
compute: Generating reference data for 100 qubits needs approximate or structured simulation on a GPU cluster for days. A single learning run needs one GPU for hours.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A quantum simulator is only useful if its interactions match the model it is meant to simulate. At small sizes, couplings can be checked one at a time. At one hundred qubits, the full interaction pattern is too large to check by brute force, and exact simulation of the reference evolution is no longer possible in most cases.

The data contains the answer, but it is hidden. Long-range couplings can look like short-range ones at the time points measured, and readout errors blur faint signals. Any method must scale in the number of qubits and in the number of measurements, and it must show when the data cannot settle a coupling.

The task is to recover the interaction graph and the coupling strengths of a 100-qubit system from quench data, using a method whose cost grows slowly with size. It should be validated on systems where exact answers are known and report its confidence for each coupling.

## Why it matters

Teams that build large analog simulators need to confirm that the device realizes its design. Condensed-matter groups use such checks to decide whether a model of a material is worth studying at scale. A result of this kind would tell them which couplings to trust before they run their main experiment.

## The benchmark

Status: **needed**.

The benchmark uses 100-qubit systems with sparse interaction graphs and known couplings, simulated with approximate methods whose accuracy is checked on smaller systems against exact evolution. The graphs and couplings form a hidden set, drawn from a seed the benchmark keepers hold back until the code is frozen. Readout error is set at 2 %. The harness compares the recovered graph and couplings with the true ones. Timing is measured on one H100 GPU.

## What exists today

Hamiltonian learning methods can handle tens of qubits when the interaction graph is known or the couplings are few. Tensor-network and Bayesian approaches have been applied to larger systems, but their accuracy depends on the state and the model. Recovery of the full graph at 100 sites is rarely tested, and no shared benchmark for it is in common use.

## Where to start

Build a learning pipeline on 10-qubit systems with exact reference data. Add a structure search that tests candidate interaction graphs against the data. Scale to 30 qubits using a tensor-network simulator for the reference. Then move to 100 qubits on a GPU, keeping cost low by sparsity and by sampling only the local observables needed. Measure recovery accuracy at each size.

## What counts

The problem is met if the relative error in couplings above 10 % of the largest is at most 5 %, the interaction graph is recovered exactly for at least 90 % of hidden systems, and a run takes at most 2 hours on one H100. Partial credit goes to methods that recover the graph exactly at 30 qubits, or that report honest confidence for every coupling at 100 qubits.
