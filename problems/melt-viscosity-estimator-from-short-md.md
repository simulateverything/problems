---
id: melt-viscosity-estimator-from-short-md
title: Zero-shear viscosity estimator from short molecular dynamics runs
short: A method that reads the viscosity of a polymer melt from a short simulation, with an honest error bar on the answer.
field: soft-matter
tags:
- viscosity
- green-kubo
- polymer melt
- molecular dynamics
- uncertainty
difficulty: 27
benchmark: needed
status: open
reviewed: false
unlocks: Melt viscosity could be estimated for a new polymer in an afternoon of simulation, with a clear sign of when the run is too short to trust.
target:
- metric: Zero-shear viscosity against a long reference run, for three bead-spring melts of different chain length
  goal: ≤ 10 % deviation
- metric: Reported error bar against the spread of independent long runs (fraction of cases where the true value lies inside the bar)
  goal: ≥ 90 % coverage
- metric: Wall time to get the viscosity to 10 % error for a 200-chain melt, one 64-core CPU node
  goal: ≤ 2 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: A reference run for each melt takes days on a GPU. The estimator itself is cheap and runs on a CPU node from stored stress data.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Produces the stress trajectories the estimator reads.
- name: HOOMD-blue
  url: https://github.com/glotzerlab/hoomd-blue
  note: A GPU engine that can make the same melts faster for long reference runs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The viscosity of a melt measures how hard it is to make it flow. One common route is the Green-Kubo method. It reads the viscosity from how the internal stress fluctuates in equilibrium. This avoids pushing the melt, but it needs long runs, because stress signals in long polymers decay slowly.

Short runs give a number that looks precise but is biased. The stress signal in a long-chain melt has a long tail, and a run that stops early cuts off the tail. The estimate then comes out too low, and the error bar from a single run is usually too small.

The task is an estimator that gives a viscosity and an honest error bar from a short run. It should correct for the truncated tail and report when a run is too short for a given chain length.

## Why it matters

Polymer modellers use viscosity to rank candidate melts for processing. On day one, a reliable short-run estimator lets them drop poor candidates early, and it stops them trusting numbers from runs that were too short.

## The benchmark

Status: **needed**.

The reference is a long equilibrium run of each bead-spring melt, using a public engine such as LAMMPS. The held-out part is a set of chain lengths and temperatures that are not used to set the tail correction. The harness compares the estimate with the reference, checks the coverage of the error bar across independent runs, and measures wall time on one 64-core node.

## What exists today

Green-Kubo and non-equilibrium shear runs are standard, and most simulation codes report stress autocorrelations. Good practice is to run long enough, but tail corrections and honest error bars are often applied by hand. Few tools give a checked error bar for long-chain melts.

## Where to start

Take one melt and record the stress every few steps for a long run. Compute the stress autocorrelation function and find where it becomes noise. Fit the tail with a sum of exponentials, and add the tail integral to the estimate. Use block averaging across independent runs to get the error bar. Check coverage on the three melts before testing new chain lengths.

## What counts

An estimator meets the target if it passes the viscosity, coverage and wall-time lines together. Partial credit goes to an estimator that passes the viscosity line for short chains only.
