---
id: cheap-binding-free-energy
title: Binding free energies to 1 kcal/mol, in one GPU-hour
short: Predict how tightly a drug candidate binds its protein, to 1 kcal/mol, fully automatically, for one GPU-hour per molecule.
field: biology
tags: [free energy, FEP, drug discovery, molecular dynamics]
difficulty: 75
benchmark: draft
status: open
unlocks: Physics-based potency prediction for every lab and every target, not just companies that can afford experts and clusters.
target:
  - metric: Relative binding free energy vs experiment, ≥ 20 protein targets
    goal: RMSE ≤ 1.0 kcal/mol
  - metric: Ranking within each congeneric series
    goal: Kendall τ ≥ 0.6 on average
  - metric: Human input
    goal: None beyond protein structure and ligand list
  - metric: Cost
    goal: ≤ 1 GPU-hour per ligand
compute: Thousands of GPU-hours to develop and validate across targets.
starting_points:
  - name: OpenFE
    url: https://openfree.energy
    note: Open free-energy workflows and an industry benchmarking effort.
  - name: OpenMM
    url: https://openmm.org
    note: Fast, scriptable GPU molecular dynamics.
  - name: Public FEP benchmark sets
    url: https://github.com/schrodinger/public_binding_free_energy_benchmark
    note: Curated protein–ligand series with experimental affinities.
proposed_by: simulateverything
added: 2026-12-01
---

## The short version

Most drugs work by sticking to a protein and stopping it. The tighter they stick, the less you need. Drug discovery spends years making molecules, one at a time, to find ones that stick well.

Physics can predict this before anyone makes the molecule. The method, free energy perturbation, slowly "morphs" one molecule into another in a simulation and measures the cost. Done well, it gets within about 1 kcal/mol of experiment, which is good enough to decide what to make next. Done well today means expert setup, careful checking and many GPU-hours per molecule.

This problem asks for the same accuracy with no expert in the loop and a fraction of the compute.

## The benchmark

Status: **draft**. Experimental affinities for many protein–ligand series are public. The benchmark holds out a set of targets and series, runs the submission on them on reference hardware with a fixed GPU-hour budget, and compares to experiment. No hand edits are allowed after the inputs are handed over.

## Where to start

- Better sampling per GPU-hour: replica exchange, alchemical enhanced sampling, smarter perturbation maps.
- Better force fields, including machine-learned corrections near the ligand.
- Automation of the steps experts do by hand today: protonation states, binding modes, water placement.
- Hybrid approaches that use ML affinity models to decide where to spend physics.

## What counts

A reproduced result meeting all four targets on the held-out set.
