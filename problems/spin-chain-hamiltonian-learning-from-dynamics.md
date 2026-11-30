---
id: spin-chain-hamiltonian-learning-from-dynamics
title: Learning couplings of a spin chain from its dynamics
short: A method that reads the couplings between qubits in a chain from how a disturbance spreads through the chain.
field: quantum-tech
tags:
- hamiltonian-learning
- spin-chain
- quench
- many-body
- couplings
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Engineers could check that a chain of coupled qubits has the interactions they designed, using only time-resolved measurements.
target:
- metric: Mean relative error in recovered nearest-neighbour couplings vs true values, 20-site chains from simulated quench data
  goal: ≤ 1 %
- metric: Number of measured time points needed for that error, vs a standard Hamiltonian tomography baseline on the same chain
  goal: ≤ 30 % of baseline
- metric: Wall time to learn a 20-site chain from 10⁶ shots of data, one H100 GPU
  goal: ≤ 15 min
compute: Exact simulation of 20 spins fits in tens of GB of memory and runs on one GPU. Test data generation takes a few GPU hours.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A chain of coupled quantum spins is a simple model of a quantum material, and a building block for quantum simulators. Its behavior is set by the couplings between neighbouring spins. Those couplings are hard to measure one by one. A common approach is to start the chain from a simple state, let it evolve, and measure how the disturbance spreads over time.

The data is rich but hard to read. Each coupling affects many measurements at once, and small couplings leave only faint traces. Methods that fit the full evolution directly need a lot of classical computing as the chain grows, and they can get stuck at wrong couplings that fit the data almost as well.

The task is to build a learning method that reads the nearest-neighbour couplings from quench data with a small number of time points. It should work at 20 sites and show how the number of time points grows with chain length.

## Why it matters

Groups that build analog quantum simulators use the learned couplings to check that a device matches its design. Materials physicists use the same method to test whether a model of a real chain is right before running larger calculations on it.

## The benchmark

Status: **needed**.

Reference data comes from exact time evolution of 20-site chains with known nearest-neighbour couplings, sampled with 10⁶ shots and 2 % readout error. The chains form a hidden set, drawn from a random seed that the benchmark keepers hold back until the code is frozen. The harness compares learned couplings with the true values and counts the time points each method needed. Timing is measured on one H100 GPU.

## What exists today

Hamiltonian learning methods based on fitting time traces, and methods based on Bayesian inference, are published and open. They work well for small chains with good data. Their cost grows quickly with chain length, and they often need dense sampling in time. Few published methods are tested on chains of 20 or more sites with a shared hidden benchmark, and the number of time points they need is not well established.

## Where to start

Build an exact evolution code for chains up to 16 sites and check it against a known Hamiltonian. Learn the couplings with a least-squares fit to local observables at a few times. Add a step that checks identifiability, so that unresolvable couplings are flagged. Scale up to 20 sites on a GPU. Compare the number of time points needed with a standard tomography fit.

## What counts

The problem is met if the mean relative error in couplings is at most 1 % and the method needs at most 30 % of the time points of the baseline. Partial credit goes to methods that work well up to 12 sites, or that reach the accuracy line on large couplings while flagging small ones honestly.
