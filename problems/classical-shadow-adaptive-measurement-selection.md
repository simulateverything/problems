---
id: classical-shadow-adaptive-measurement-selection
title: Adaptive measurement choice for classical shadow tomography
short: A method that picks the most useful measurements on the fly to learn properties of a quantum state with fewer shots.
field: quantum-tech
tags:
- classical-shadows
- tomography
- quantum-state
- measurement
- sampling
difficulty: 42
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could check many properties of a prepared quantum state with far fewer runs, so state checks would cost less machine time.
target:
- metric: Mean relative error on 100 random observables, 12-qubit simulated states, vs exact expectation values
  goal: ≤ 2 %
- metric: Number of shots needed for that error, vs random Pauli classical shadows on the same states
  goal: ≤ 40 % of baseline
- metric: Post-processing time for 10⁵ measurement snapshots, one 64-core CPU node
  goal: ≤ 30 s
compute: Generating the test states and exact values needs a workstation with a few hundred GB of memory for 12 qubits. Analysis fits on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Measuring a quantum state directly is expensive. A full description of an n-qubit state needs an exponential number of parameters. Classical shadows are a way to learn many properties of a state from a modest number of random measurements. Each run measures in a random basis and stores a snapshot. Averages over the snapshots estimate the properties asked for.

Random measurements are simple but wasteful. Some properties are best learned from particular bases, and an unlucky random choice can need many more shots. Choosing bases well requires knowing something about the state already, which the experimenter often does not have.

The task is to build a method that chooses measurement bases adaptively, using the data already collected, so that a given set of observables is learned to a target accuracy with fewer shots. It should keep the unbiased estimates that make classical shadows useful.

## Why it matters

Teams that prepare entangled states on quantum hardware need to check fidelity, correlations and other properties after each change to a circuit. A method that needs fewer shots lets them run more checks per day. It also helps quantum chemists who want to estimate energies from measured states.

## The benchmark

Status: **needed**.

The test set is 12-qubit states generated from random circuits and from noisy versions of known target states, with 100 random observables for each state. The exact expectation values are computed with a state-vector simulator on one large-memory node. The state and observable seeds are held back until the code is frozen. The harness reports the relative error and the shots used for each method. Timing is measured on one 64-core CPU node.

## What exists today

Random Pauli and random Clifford classical shadows are open and widely used, and they have proofs that they work for many observables. Their shot counts can be large when a property is supported on a few qubits. Some adaptive schemes have been proposed for specific families of observables. A general method that adapts well across many observables and states, and is tested on a shared benchmark, is still missing.

## Where to start

Implement random Pauli shadows first and check the baseline error and shot count. Next, estimate from early snapshots which measurement bases reduce the variance of each observable. Use that to choose bases for later shots, while keeping the estimator unbiased. Test on states with known structure, such as GHZ-type states and noisy circuit outputs. Report how the gain depends on the observable set.

## What counts

The problem is met if the mean relative error is at most 2 % and the method uses at most 40 % of the shots of random Pauli shadows. Partial credit goes to methods that meet the accuracy line for a fixed observable family, or that reduce shots by a smaller margin with fully unbiased estimates.
