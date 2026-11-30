---
id: gpu-semiempirical-qm-region
title: A GPU-fast quantum region for enzyme QM/MM that stays accurate
short: A fast quantum calculation for the reactive part of an enzyme, accurate enough to trust its reaction energies.
field: biology
tags:
- semi-empirical
- gpu
- qm/mm
- quantum chemistry
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Enzyme simulations could use quantum forces at every step of a long run, instead of a coarse model, which makes bond-breaking steps far easier to trust.
target:
- metric: Mean absolute error of reaction energies for held-out enzyme-like reactions, against a range-separated DFT reference
  goal: ≤ 2 kcal/mol
- metric: Time for one energy and gradient of a 200-atom quantum region, one H100 GPU
  goal: ≤ 0.5 s
- metric: Energy conservation over a 10 ps quantum-region trajectory, against the reference code
  goal: drift ≤ 0.1 kcal/mol per ps
compute: Porting and validating the method needs a few GPU-months of testing. Each run then needs one GPU for the quantum part.
starting_points:
- name: xtb
  url: https://github.com/grimme-lab/xtb
  note: Open semi-empirical quantum code, a common base for fast quantum regions.
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open Python quantum chemistry package, useful for building the DFT reference.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The quantum part of an enzyme model is the bottleneck of every QM/MM run. A full density functional calculation on a few hundred atoms is slow, so runs are short and sampling is thin. Semi-empirical methods are much faster, but they simplify the quantum physics, and their reaction energies can be off by several kcal/mol.

Modern semi-empirical codes give useful answers for many organic reactions, but their accuracy for bond-breaking and transition-metal chemistry is patchy. Porting them to graphics processors is possible, but the parts that matter most for accuracy, such as the dispersion terms and the handling of charge transfer, are easy to get subtly wrong.

The problem asks for a GPU implementation of a semi-empirical quantum method, tuned for enzyme-sized quantum regions, that gives energies and forces close to a range-separated DFT reference while running very fast. It should keep energy conservation in a dynamics run, so that it can be used for long simulations.

## Why it matters

Computational enzymology groups use these models to run many reaction trajectories and sample reactive shapes. On day one, a team would sample the reaction in a dozen mutants and compare the barriers across the set in a single week.

## The benchmark

Status: **needed**.

Reference energies and forces come from range-separated DFT calculations on enzyme-like model reactions, generated with an open code such as PySCF or ORCA at a fixed level of theory. Reactions are held out by reaction class, and a blind set generated after the code is frozen gives the final score. The harness measures reaction-energy error, time per gradient on one H100 GPU, and drift in a short dynamics run.

## What exists today

Open semi-empirical codes such as GFN-xTB run on a laptop and handle many organic and biomolecular systems well. Their reaction energies for bond breaking and for metal sites can carry errors of several kcal/mol. GPU versions exist for some methods, but they are not yet a standard part of enzyme QM/MM workflows.

## Where to start

Profile an open semi-empirical code on a 200-atom enzyme model and find the matrix steps that dominate. Port the two-electron integral and diagonalisation steps to the GPU, keeping double precision where it matters. Validate each step against the CPU code, then against the DFT reference set. Test energy drift in a short dynamics run before any larger benchmark.

## What counts

Full credit needs the accuracy, speed and drift targets together on the blind set. Partial credit goes to a GPU port that meets the speed target and matches the CPU code to numerical precision, even if it misses the reaction-energy target.
