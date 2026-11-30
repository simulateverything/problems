---
id: cycle-benchmarking-pauli-noise-inference
title: Inferring Pauli error rates from cycle benchmarking data
short: A tool that reads benchmarking experiments and estimates how often each kind of error hits each gate on a chip.
field: quantum-tech
tags:
- cycle-benchmarking
- pauli-noise
- error-rates
- benchmarking
- characterization
difficulty: 26
benchmark: needed
status: open
reviewed: false
unlocks: Engineers could see which gates and which qubits limit a chip, and fix those first, using one set of benchmarking runs.
target:
- metric: Largest absolute error in recovered Pauli error rates vs ground truth, 1000 random 10-qubit simulated noise models
  goal: ≤ 10⁻³
- metric: Number of circuit executions needed to reach that accuracy, vs standard cycle benchmarking on the same simulated device
  goal: ≤ 50 % of baseline
- metric: Analysis wall time for 10⁶ shots over 20 qubits, one 64-core CPU node
  goal: ≤ 60 s
compute: Generating the simulated data needs a few CPU hours with a Clifford circuit simulator. The analysis itself should run on a laptop.
starting_points:
- name: Stim
  url: https://github.com/quantumlib/Stim
  note: Fast open simulator for noisy stabilizer circuits, suitable for generating ground-truth benchmarking data.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Every quantum chip has errors. Some gates fail more often than others, and some qubits are worse than their neighbours. Cycle benchmarking runs many random sequences of a gate layer, and it measures how fast the signal decays. From that decay, the experimenter can estimate the average error of each layer. What they usually want is finer: which kind of error occurs, and on which gate.

The hard part is that the data mixes many error rates together. Some combinations of errors look the same in the measured decays, so the answer is not unique without extra assumptions. Shot noise makes small rates difficult to pin down.

The task is a tool that takes benchmarking data and returns a full Pauli error model for each layer, with an honest estimate of the uncertainty. It should work on tens of qubits and say which parts of the model the data cannot determine.

## Why it matters

Hardware teams use layer-by-layer error rates to decide where to put error correction, which qubit pairs to use, and which pulse to re-tune. A team that gets a clear error map on day one can shift its next week of work toward the worst gates.

## The benchmark

Status: **needed**.

The ground truth is a set of 1000 random 10-qubit Pauli noise models, each run through an open Clifford simulator to produce shot data. The models are generated from a random seed that is held back until the code is frozen, so the code cannot be tuned to the test set. The harness compares each recovered rate with the value used to generate the data and counts how many executions each method needed. Timing is measured on one 64-core CPU node.

## What exists today

Open quantum characterization packages implement standard cycle benchmarking and report average error per layer. Some also fit a sparse Pauli model under extra assumptions, such as that all errors are local. Those assumptions break down on crosstalk-heavy devices. Current methods can usually recover the largest rates, but small rates on large layers are poorly determined and often reported with error bars that are too narrow.

## Where to start

Simulate noisy layers with known Pauli rates and check that the standard analysis recovers the average error first. Then fit the full Pauli model using a least-squares or maximum-likelihood step with a sparsity penalty. Use the simulated truth to test which parameters are identifiable. Add a step that picks the next set of circuit depths to reduce the largest uncertainty. Compare the number of executions against the standard protocol.

## What counts

The problem is met if the largest recovered Pauli rate error is at most 10⁻³ and the method needs at most half the executions of standard cycle benchmarking. Partial credit goes to methods that recover the average error per layer accurately with honest uncertainties, even without the full model.
