---
id: long-range-mlip-ionic-ceramics
title: Machine-learned potentials with long-range electrostatics for ceramics
short: A potential for ionic ceramics such as oxides that handles the long-range electric pull between charged atoms, which short-range models miss.
field: materials
tags:
- ceramics
- electrostatics
- machine-learned-potentials
- oxides
- ionic-solids
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Oxide ceramics and solid electrolytes could be simulated at realistic scale and temperature, including surfaces and interfaces where charge is redistributed.
target:
- metric: Energy and force errors against DFT, blind set of 500 structures of MgO, Al₂O₃ and doped zirconia, including surfaces
  goal: ≤ 10 meV per atom and ≤ 0.1 eV/Å
- metric: Surface energy of MgO (100) against DFT reference with the same functional
  goal: within 5 %
- metric: Phonon frequencies of MgO against measured values
  goal: ≤ 5 % error
- metric: Wall time for a 10⁵-atom slab run for 10⁶ steps, one H100 GPU
  goal: ≤ 72 h
compute: Reference DFT on ionic slabs is costly, with several thousand structures including surfaces. Training and molecular dynamics need one GPU.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Provides Ewald and particle-mesh solvers for long-range charges, and charge-equilibration methods.
- name: Materials Project
  url: https://materialsproject.org
  note: A public source of oxide structures and DFT energies for checking the bulk data.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most machine-learned potentials describe atoms only within a short distance, a few times the size of a bond. Ionic ceramics such as oxides, and the solid electrolytes made from them, are held together by charges whose pull extends further. Charge also moves when atoms move, for example near a surface or an interface. A short-range model can fit the bulk well and still fail at surfaces and at charged defects.

This problem asks for a potential that adds a physically correct long-range electrostatic part, with charges that respond to the local environment, to a machine-learned short-range model. It should be trained on quantum data for oxide bulk, surfaces and doped structures, and should predict the energies, forces and phonons that a fixed-charge model gets wrong.

The main difficulty is combining the learned part with a long-range sum that stays fast on a graphics card and remains consistent with the quantum charges it is trained on.

## Why it matters

Materials scientists modelling oxide catalysts, electrolytes and protective coatings need to see how surfaces and interfaces behave at temperature. On day one they would run slab simulations of oxide surfaces, or of surfaces near a dopant, for properties they cannot yet compute.

## The benchmark

Status: **needed**.

Reference data come from DFT with one functional and fixed settings, on bulk, surface and doped structures of MgO, Al₂O₃ and zirconia, with charges from a standard partitioning scheme. Phonon frequencies of MgO are compared with published measurements. A blind set of 500 structures is generated after the code is frozen and labelled by the benchmark keepers. The harness reports energy, force, surface energy and phonon errors, and timing on one H100 GPU.

## What exists today

Charge-equilibration and fixed-charge potentials handle electrostatics, and some machine-learned models add a long-range term. Published models are usually fitted to bulk data and tested on few surfaces. Ewald-type sums are standard for fixed charges, but coupling them to learned, environment-dependent charges and keeping them accurate at surfaces is hard to validate across oxides.

## Where to start

Start with MgO alone, bulk and the (100) surface. Compare a fixed-charge model with a short-range machine-learned model, and measure the surface energy error. Add a charge-equilibration step with a learned electronegativity. Use a standard Ewald or particle-mesh sum for the long-range part. Check that forces are consistent with the energy using a finite-difference test. Extend to Al₂O₃ and doped zirconia only after MgO passes.

## What counts

A solution meets the target if energy, force, surface energy, phonon and timing goals all hold on the blind set. Partial credit goes to a correct MgO model that meets the surface and phonon goals, or to a model that also handles one additional oxide.
