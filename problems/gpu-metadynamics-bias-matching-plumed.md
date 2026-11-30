---
id: gpu-metadynamics-bias-matching-plumed
title: A GPU metadynamics bias that matches the PLUMED reference
short: A graphics-card version of a standard enhanced sampling bias, so that the protein is pushed to explore new states at high speed.
field: biology
tags:
- metadynamics
- enhanced sampling
- gpu
- collective variables
- plumed
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Metadynamics runs could be done on a single GPU at full speed, so that more collective variables and longer runs fit a normal budget.
target:
- metric: Free energy surface vs the PLUMED reference on 10 held-out systems, same collective variables and bias settings
  goal: RMSD ≤ 0.5 kcal/mol over the sampled region
- metric: Bias force agreement with the reference at each step, same system
  goal: relative error ≤ 10⁻⁴
- metric: Overhead of the bias relative to plain MD, one H100 GPU, 50,000-atom system
  goal: ≤ 10%
- metric: Licence
  goal: OSI-approved, builds from source
compute: Engineering work for a few weeks. Testing needs one GPU and the reference code.
starting_points:
- name: PLUMED
  url: https://www.plumed.org
  note: The reference implementation of metadynamics and many collective variables.
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: A GPU engine that can host a custom bias force.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Metadynamics pushes a simulation away from states it has already visited, by adding a small hill of energy each time. Over time, the hills fill the free energy wells and reveal the barriers. It is a standard tool, but the bias must be added at every step, and on large systems the cost adds up.

The method is well specified, so the work is faithful porting. The bias must match the reference exactly, including the way hills are placed and the way the collective variables are computed. A port that is fast but changes the free energy surface is not useful.

The task is to write a GPU metadynamics bias for a standard set of collective variables that matches the reference free energy surfaces and adds little overhead to a large simulation.

## Why it matters

Groups that use enhanced sampling to map free energy surfaces of proteins and ligands. They use it on day one to run metadynamics on a single GPU for a system that would otherwise need a cluster.

## The benchmark

Status: **needed**.

Use a set of systems with fixed collective variables and bias settings, and hold out ten systems not used in development. Run the reference and the GPU bias on the same starting structures and random seeds, and compare the free energy surfaces and bias forces. Time the overhead on one H100 for a 50,000-atom system.

## What exists today

The PLUMED library is the standard implementation and runs with many engines. GPU support exists in some engine integrations, but a standalone GPU bias that is checked against the reference on a fixed set of systems is less common. The overhead on very large systems is a practical limit for many users.

## Where to start

Begin with the simplest collective variable, a distance, and match the reference bias exactly on a small system. Port the hill deposition and the grid, then add the more complex collective variables one at a time. Compare the bias forces at each step against the reference before comparing free energy surfaces. Keep a list of the settings you tested.

## What counts

Meeting all targets earns full credit. Partial credit goes to a bias that meets the surface agreement target on held-out systems, even if the overhead target is missed.
