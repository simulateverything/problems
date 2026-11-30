---
id: mlip-sputtering-yield-md
title: Machine-learned potential for plasma sputtering in tungsten
short: A fast trained model of atomic forces that lets simulations predict how many wall atoms a hot plasma knocks loose.
field: plasma
tags:
- sputtering
- machine learning potential
- tungsten
- molecular dynamics
- plasma-wall
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Sputter yields for new wall alloys and ion mixes could be computed instead of measured one by one, speeding up wall choices.
target:
- metric: Sputter yield vs reference ab initio or experimental values, held-out ion energies and angles
  goal: Within 20%
- metric: Energy and force error vs ab initio reference on a held-out configuration set
  goal: Force MAE ≤ 0.05 eV/Å
- metric: Wall time for 10⁴ impacts, one H100 GPU
  goal: ≤ 12 hours
compute: Training needs a reference database of ab initio energies and forces, which costs thousands of CPU-hours. Each sputtering run is a molecular dynamics job of many impacts.
starting_points:
- name: MACE
  url: https://github.com/ACEsuit/mace
  note: Open machine-learned interatomic potential code, a practical base for a trained model.
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Molecular dynamics engine that runs impact simulations with a learned potential.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a hot plasma hits a wall, ions strike the surface and knock out atoms. This sputtering sets how fast the wall erodes and how many wall atoms end up in the plasma. The number of atoms removed per ion, the sputter yield, depends on the ion energy, the angle and the material.

Accurate yields come from molecular dynamics, where each impact is simulated atom by atom. That needs forces accurate enough to capture collisions and bond breaking. Quantum calculations give such forces but are far too costly for many impacts. Classical potentials are cheap but often inaccurate for high-energy collisions.

This problem asks for a machine-learned potential for tungsten under plasma impacts. It must reproduce reference forces and sputter yields on held-out cases, and run ten thousand impacts in about half a day on one GPU.

## Why it matters

Fusion wall materials teams need sputter yields for candidate alloys and ion mixes. On day one, a team would run the potential on its shortlist of wall alloys and compare the yields to pick the next material to test.

## The benchmark

Status: **needed**.

Reference data are ab initio energies and forces on a public set of tungsten configurations, including collision geometries, and measured sputter yields from published experiments. A held-out set of ion energies and angles is generated with a fixed seed after the potential is frozen, and each impact is checked against a reference calculation at that energy.

The harness reports force error, yield error and wall time on one H100 GPU.

## What exists today

Machine-learned potentials for metals are now common, and some are accurate away from high-energy collisions. Classical potentials are used for sputter studies and are fast, but they are less reliable for energetic impacts. Honest status: accurate forces exist for many metals, but a validated potential for plasma-energy impacts on tungsten and its alloys is not standard.

## Where to start

Build a training set of ab initio forces on short collision trajectories at several energies, then fit a potential with an open framework. Add a short-range repulsive term to stabilize very close approaches. Validate on held-out collisions and on the reference yields. Run the sputter study with many random impact sites and report the spread.

## What counts

A potential that meets the yield and force targets on held-out cases, and runs ten thousand impacts in twelve hours on one H100 GPU, meets the goal. Partial credit goes to a potential that meets the force target without the yield target, or that covers only normal incidence.
