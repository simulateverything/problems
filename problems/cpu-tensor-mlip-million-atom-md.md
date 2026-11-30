---
id: cpu-tensor-mlip-million-atom-md
title: Machine-learned potential molecular dynamics for millions of atoms on CPUs
short: A way to run a machine-learned potential on ordinary CPU clusters for millions of atoms, where many labs have compute but few graphics cards.
field: materials
tags:
- cpu
- machine-learned-potentials
- molecular-dynamics
- parallel-computing
- performance
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Labs without GPU clusters could run million-atom simulations of alloys with accurate potentials, so their choice of model would not depend on which hardware they can reach.
target:
- metric: Maximum relative force difference from the reference model implementation, on 1,000 random configurations
  goal: ≤ 10⁻⁵
- metric: Throughput for a 10⁶-atom metal alloy box, one 64-core CPU node
  goal: ≥ 10⁵ atom-steps per second
- metric: Relative energy error after a 10⁶-step constant-energy run, against the reference implementation
  goal: ≤ 10⁻⁴
- metric: Parallel efficiency for a 10⁷-atom system on 16 nodes of 64 cores each, relative to 1 node
  goal: ≥ 70 %
compute: CPU cluster time for testing, a few hundred core-hours per benchmark. No GPU is needed.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: A large-scale molecular dynamics code with parallel CPU support into which a potential can be plugged.
- name: DeePMD-kit
  url: https://github.com/deepmodeling/deepmd-kit
  note: Has a LAMMPS interface for trained machine-learned models, useful as a reference.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Machine-learned potentials are often run on graphics cards, which are fast but not always available. Many research clusters are made of CPUs, and the same potential can run far more slowly there. That pushes labs towards cheaper and less accurate models, or towards smaller systems. Running a neural potential efficiently on CPUs is a different problem from running it on a graphics card, because memory and vector units behave differently.

This problem asks for an engine that runs a trained machine-learned potential across many CPU nodes, reproducing the forces of the reference model to high precision. It should handle systems of millions of atoms and include a clear scaling test. It should accept common model architectures and be verified on alloy boxes and molecular dynamics runs.

The main work is in neighbour handling, data layout and communication between nodes, so that the model's arithmetic is not lost to overhead.

## Why it matters

Groups with CPU-only university clusters that study alloys, ceramics or grain structures need million-atom runs that they can repeat. On day one they would run a set of alloy simulations across many nodes at once with a machine-learned potential.

## The benchmark

Status: **needed**.

The reference is the original model's own implementation, run on the same trained weights for alloy boxes of 10³ to 10⁶ atoms. Forces are compared on 1,000 random configurations, and energy drift over a 10⁶-step constant-energy run is compared with the reference. Throughput and parallel efficiency are measured on one 64-core CPU node and on 16 nodes of the same type. A held-out set of weights and configurations, produced after the code is frozen, is used for the final check.

## What exists today

Trained potentials from several popular open machine-learned models can be run through LAMMPS interfaces, but the reference implementations are usually written for graphics cards. CPU performance is often not the main focus, and speeds on clusters for million-atom systems are seldom measured at scale. A tuned, verified CPU engine with published scaling results is not yet standard.

## Where to start

Start with a small trained model and a single alloy box. Profile the reference code on one CPU node to find where time goes. Write a neighbour list and a batched evaluation of the model's main layers that uses vector instructions. Check forces to the target precision on random configurations. Then add domain decomposition across nodes, and test scaling on 2, 4, 8 and 16 nodes. Keep profiling results in a log.

## What counts

A solution meets the target if force, energy-drift and throughput goals hold on one node, and parallel efficiency reaches 70 % on 16 nodes. Partial credit goes to a single-node engine that meets the accuracy and throughput goals, or to a multi-node version that scales well but is slower than the throughput target.
