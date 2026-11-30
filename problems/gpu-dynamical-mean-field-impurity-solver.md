---
id: gpu-dynamical-mean-field-impurity-solver
title: GPU solver for dynamical mean-field impurity problems
short: A graphics-card solver for the small quantum problem at the core of a method that treats strongly interacting electrons in a solid.
field: materials
tags:
- dmft
- strongly-correlated
- gpu
- quantum-impurity
- solids
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Correlated materials researchers could run DMFT on many compounds and temperatures in a day, which now takes a cluster-week per compound.
target:
- metric: Impurity Green's function against an exact diagonalisation or established quantum Monte Carlo reference, for held-out impurity problems
  goal: Error ≤ 1 % at low frequencies
- metric: Spectral function of a held-out correlated metal against measured photoemission spectra
  goal: Peak positions within 0.1 eV
- metric: Wall time for one impurity solve at low temperature, one H100 GPU
  goal: ≤ 1 hour
compute: A GPU for each impurity solve. The solver runs many times in a full DMFT loop, so per-solve time sets the cost of a material.
starting_points:
- name: TRIQS
  url: https://triqs.github.io/triqs
  note: An open toolkit for quantum many-body calculations, with a reference for the impurity model and its measurement tools.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Dynamical mean-field theory is a method for electrons that are strongly interacting, such as those in some oxides, nickelates and heavy-fermion compounds. It maps the solid onto a single quantum impurity that must be solved at each step of a self-consistent loop. The impurity solver is usually the bottleneck, and it runs on CPUs for hours or days.

The solver must be accurate at low temperature, where the physics is most interesting, and at the same time it must be fast enough to run in a loop. Current solvers trade one for the other, and few are written for graphics cards.

The ask is a GPU impurity solver that reproduces reference results on held-out problems, runs one solve at low temperature in under an hour on one GPU, and can be used in a full DMFT loop for a correlated metal.

## Why it matters

Researchers who study correlated electrons in oxides and heavy-fermion metals would use it on day one. They would run DMFT on a compound, compare the spectrum with photoemission, and test which interaction strength fits the data.

## The benchmark

Status: **needed**.

Reference data are exact diagonalisation and established quantum Monte Carlo results on impurity problems with known answers, and measured photoemission spectra for a set of correlated metals from published studies. The benchmark keepers hold back a set of impurity problems and metals that is not released. The harness reports the Green's function error on the held-out impurity set, the peak error on the held-out spectra, and the wall time on one H100 GPU.

## What exists today

Several open toolkits provide impurity solvers, including exact diagonalisation and continuous-time quantum Monte Carlo, and they are accurate for many cases. Their cost grows quickly at low temperature, and most are run on CPUs. GPU versions exist for some solvers but are less tested on held-out problems.

## Where to start

Start with an impurity problem that has an exact answer, such as a small model with few orbitals, and check the Green's function against exact diagonalisation. Port the most expensive loop to the GPU, and time it at a moderate temperature. Then extend to a low temperature and compare with a quantum Monte Carlo reference. Test a full DMFT loop on one correlated metal last.

## What counts

Meeting the target needs the Green's function error, the spectral agreement and the wall time together. Partial results are a GPU solver that matches exact diagonalisation on small models, and a timing result at one low temperature.
