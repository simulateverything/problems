---
id: automatic-eam-fitting-binary-alloy
title: Automatic fitting of embedded-atom potentials for alloys
short: A tool that builds a working potential for a two-metal alloy from public reference data, without an expert tuning every parameter by hand.
field: materials
tags:
- embedded-atom
- potential-fitting
- alloys
- automation
- metals
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: A materials group could get a usable first potential for a new two-metal alloy in a day, and then decide whether a costly machine-learned model is worth building.
target:
- metric: Mean absolute error in cohesive energy against DFT, for 20 ordered binary-alloy structures not used in fitting
  goal: ≤ 0.1 eV per atom
- metric: Mean relative error in lattice constants against DFT, same 20 structures
  goal: ≤ 2 %
- metric: Mean relative error in elastic constants of the pure metals against measured values
  goal: ≤ 10 %
- metric: Wall time to produce a fitted potential for a new element pair, one 64-core CPU node
  goal: ≤ 12 h
compute: CPU time, a few hours per fit on one node. The reference data come from public databases, so the first version needs no new quantum runs.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Reads EAM potential files and is the test bed for each fit.
- name: Materials Project
  url: https://materialsproject.org
  note: A public source of DFT structures and energies for pure metals and simple alloys.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Embedded-atom potentials are simple, fast models for metals. Each one is a small set of functions that describe pair repulsion, electron density and the energy of embedding an atom. Published potentials exist for many pure metals and some pairs, but a new alloy often has none. The usual route is an expert fitting the functions by hand, which can take weeks.

This problem asks for an automatic fitting tool. Given two elements, it should use public quantum reference data for pure metals and simple alloy structures, fit the functions, and write a file that a standard molecular dynamics code can read. The fit must hold up on alloy structures it did not see during fitting, and must reproduce the elastic constants of the pure metals.

The hard part is not the optimiser. It is choosing functional forms and weights so that the fit does not lock onto a few reference points and fail elsewhere.

## Why it matters

Groups studying a new alloy, such as a structural steel model or a solder, need a first potential to look at mixing and to decide whether a costlier model is worth building. With this tool they could run a first set of simulations on day one.

## The benchmark

Status: **needed**.

Reference data are DFT lattice constants, cohesive energies and mixing energies for pure metals and simple ordered binary structures, taken from public databases such as the Materials Project. The fit uses one set of structures. A hidden set of 20 alloy structures, generated after the code is frozen and kept by the benchmark keepers, scores the potential. Experimental elastic constants for pure metals give an independent check. Reference hardware is one 64-core CPU node.

## What exists today

Several research codes have automated parts of the fitting process, and published embedded-atom potentials exist for many binary metal pairs in public repositories. Coverage is uneven, and fits are seldom tested on structures outside the training set. A general automated fitter for arbitrary pairs, with a shared benchmark, is not yet a standard tool.

## Where to start

Use the Materials Project for reference data, and write a small script that builds each structure with ASE. Start with a standard functional form for one pure metal and fit only its lattice constant and cohesive energy. Add the elastic constants next, then the alloy structures. Keep 20 structures held back from the start. Use a global optimiser followed by local refinement, and check each fit in LAMMPS before adding more data.

## What counts

A solution meets the target if the held-out alloy structures reach the cohesive-energy and lattice-constant goals and the output runs in LAMMPS within the time limit. Partial credit goes to a working fit for pure metals, or to a fit for one binary pair that reaches the held-out goals.
