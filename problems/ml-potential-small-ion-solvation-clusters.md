---
id: ml-potential-small-ion-solvation-clusters
title: Learned potential for gas-phase ion solvation clusters
short: A learned model of how small ions bind to a handful of solvent molecules, accurate enough to predict cluster structures and energies.
field: chemistry
tags:
- machine learning potential
- ions
- clusters
- solvation
- molecular dynamics
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Ion-solvent clusters could be sampled over long timescales with near-quantum energies, giving chemists a way to study ion pairing and early solvation.
target:
- metric: Mean absolute error in cluster binding energies versus CCSD(T) at the complete basis set limit, on held-out clusters of halide, alkali and ammonium ions with up to 6 water or methanol molecules
  goal: ≤ 0.5 kcal/mol
- metric: Mean absolute error in forces versus the same reference, on held-out cluster geometries
  goal: ≤ 1 kcal/mol/Å
- metric: Time for a 10-picosecond molecular dynamics run of a 30-atom cluster, one H100 GPU
  goal: ≤ 1 h
compute: A few CPU-months to generate coupled cluster references for cluster geometries and a few GPU-days to train. Dynamics are cheap once trained.
starting_points:
- name: MACE
  url: https://github.com/ACEsuit/mace
  note: Open machine-learned potential framework that can be trained on ion-cluster data.
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library for running dynamics and comparing binding energies.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When an ion dissolves, the first few solvent molecules bind to it strongly and change how it behaves. These small clusters are hard to study experimentally, and their energies are sensitive to details that simple models miss. Coupled cluster gives reliable binding energies for small clusters but cannot be used for long dynamics.

The problem is to train a learned potential on coupled cluster data for ion and solvent clusters, so that it reproduces binding energies and forces on geometries it has not seen, including clusters of up to six solvent molecules. The model must also be stable for long molecular dynamics runs.

A good model would let researchers study the early steps of solvation with reliable energies over nanosecond timescales.

## Why it matters

Electrochemists and atmospheric chemists need to know how ions cluster with solvent before they build larger models. On day one, a group studying ion pairing in a new electrolyte could run long dynamics of the first solvation shell and compare the binding patterns with their measurements.

## The benchmark

Status: **needed**.

Reference energies and forces come from complete basis set coupled cluster calculations on cluster geometries, generated before training is frozen. A held-out set of clusters with ion and solvent combinations not used in training is chosen once by the benchmark keepers. The harness reports binding energy and force errors on that set and times a 10-picosecond run of a 30-atom cluster on one H100 GPU.

## What exists today

Learned potentials for small ion-water clusters exist and reach errors of a few tenths of a kcal/mol in tested cases. Coverage of other solvents and ion types is limited, and transfer to clusters with more solvent molecules is less tested. Standard force fields are much faster but often misplace the binding energies.

## Where to start

Start with one ion and water, compute the binding energies of clusters up to four waters, and train a model on those. Test on clusters with more waters and on other ions. Add data where the model fails, and check the energy ordering of isomers as well as absolute energies. Run short dynamics to check stability before the held-out test.

## What counts

A submission meets the target if held-out binding energies are at or below 0.5 kcal/mol, forces at or below 1 kcal/mol/Å, and a 10-picosecond run of a 30-atom cluster takes an hour or less on one H100. Partial credit goes to a model that meets the target for one ion family and to a stable dynamics run on clusters with up to four solvent molecules.
