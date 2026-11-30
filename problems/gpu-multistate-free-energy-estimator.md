---
id: gpu-multistate-free-energy-estimator
title: GPU estimator that turns simulation windows into one free energy
short: A fast, graphics-card version of a standard statistical tool that combines many simulation windows into one free energy number and its error.
field: biology
tags:
- free energy
- mbar
- statistical estimator
- gpu
- molecular simulation
difficulty: 15
benchmark: needed
status: open
reviewed: false
unlocks: Free energy analysis would stop being a bottleneck after each simulation, so that a full set of ligand pairs could be analysed in minutes rather than hours.
target:
- metric: Free energy differences vs the reference estimator, same input energies, 200 held-out windowed datasets
  goal: ≤ 0.01 kT per estimate, maximum
- metric: Reported uncertainty vs the reference estimator's uncertainty, same inputs
  goal: within 5% in relative terms
- metric: Wall time for 40 windows with 500,000 samples each, one H100 GPU
  goal: ≤ 10 s
- metric: Licence
  goal: OSI-approved, builds from source
compute: Engineering work for a few weeks. Testing needs one GPU and a set of stored energy matrices from earlier runs.
starting_points:
- name: pymbar
  url: https://github.com/choderalab/pymbar
  note: A reference implementation of the multistate estimator, used to check the GPU version.
- name: OpenFE
  url: https://github.com/OpenFreeEnergy/openfe
  note: A workflow framework where a faster analysis step would plug in.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An alchemical free energy calculation runs many simulations at different settings, then joins them into one answer. The standard joining method, the multistate Bennett acceptance ratio, is accurate but scales poorly when there are many windows or many samples.

The method is well known, so the challenge is engineering. The estimator needs to be exact, which means matching the reference to tight tolerances. It also needs to handle the numerical edge cases where windows overlap poorly.

The task is to write a GPU version of the estimator that gives the same free energies and uncertainties as the reference, with a large speed-up on realistic inputs.

## Why it matters

Teams that run alchemical free energy calculations on many ligands. They use it on day one to cut the analysis step after each simulation, so that the queue of finished runs clears faster.

## The benchmark

Status: **needed**.

Use stored energy matrices from published free energy runs and from synthetic data with known answers, and compare each estimate with the reference implementation on the same inputs. The test set is generated after the GPU code is frozen, so it was not used in development. Time 40 windows with 500,000 samples each on one H100, and report the median.

## What exists today

The reference estimator is an open, well-tested Python and NumPy package. It is accurate, but it runs on the CPU and slows down as the number of windows and samples grows. GPU versions exist inside some research codes, though they are not always packaged as standalone, documented tools.

## Where to start

Port the core linear algebra first, then the iterative solver for the self-consistent equations. Test each step against the reference on small random inputs before moving to real energy matrices. Keep numerical precision matched to the reference, and check the edge cases with poor overlap between windows. Package the result behind the same function signature as the reference, so that it is a drop-in replacement.

## What counts

Meeting all targets earns full credit. Partial credit goes to a port that meets the agreement target on all test inputs, even if the timing target is missed.
