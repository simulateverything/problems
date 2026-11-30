---
id: conventional-superconductor-tc-workflow
title: An automated workflow from crystal structure to superconducting Tc
short: A workflow that takes a crystal structure of a conventional superconductor and returns its predicted transition temperature, with no hand steps.
field: quantum-matter
tags:
- tc-prediction
- electron-phonon
- workflow
- conventional-superconductors
- automation
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Materials groups could screen new metallic compounds for superconductivity overnight, and could tell which predictions are reliable enough to test.
target:
- metric: Predicted critical temperature for 25 held-out conventional superconductors, against the measured values, mean relative error
  goal: ≤ 15%
- metric: Fraction of the 25 held-out compounds that run to completion with no manual steps
  goal: ≥ 90%
- metric: Wall time per compound for the full workflow on the reference cluster, one 64-core CPU node
  goal: ≤ 24 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: About a day per compound on one CPU node. Most of the cost is in the phonon step.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: The open density functional and phonon code at the start of the workflow.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Conventional superconductors are metals whose electrons pair through lattice vibrations, and their transition temperature can now be predicted from first principles. The chain of steps is well defined: relax the structure, compute the electronic states and phonons, get the coupling, and solve the pairing equations. Each step is standard, but they are usually run by hand.

Hand-run workflows are slow and hard to repeat. Choices such as the smearing, the grid and the Coulomb parameter change the answer, and different groups make different choices.

The task is to build an automated workflow that takes a crystal structure of a conventional superconductor and returns a predicted critical temperature with fixed, documented settings. It must run unattended on held-out compounds and match their measured values within the target.

## Why it matters

Materials groups searching for new conventional superconductors would use it on day one to rank candidate metals by predicted transition temperature, and to decide which ones to synthesise.

## The benchmark

Status: **needed**.

The reference is the measured transition temperature for each compound. The benchmark keepers choose 25 held-out conventional superconductors after the workflow is frozen, and they are run with the workflow's fixed settings and no per-case tuning. Reference hardware is one 64-core CPU node. The harness reports the mean error, the completion rate and the run time per compound.

## What exists today

Conventional superconductor calculations of this kind have been done for many metals in the literature, with good agreement for simple cases. Most are done by hand with settings tuned per compound. Fully automated, documented workflows with a held-out test are not yet a standard part of the field.

## Where to start

Run the workflow on one simple elemental superconductor and compare with its measured transition temperature. Add the automated convergence steps for the grids and smearing, and fix the settings on a training set of compounds. Then run the 25 held-out compounds without changes and record the failures.

## What counts

Meets the target if the error, completion and time lines hold on the held-out compounds. Partial credit goes to a workflow that matches measured values for elemental superconductors within 15% and to one that completes on at least 80% of the held-out set.
