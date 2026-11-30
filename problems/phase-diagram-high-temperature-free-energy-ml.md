---
id: phase-diagram-high-temperature-free-energy-ml
title: Full alloy phase diagrams from machine-learned free energies at high temperature
short: A method that computes a metal alloy's phase diagram directly from atomic simulations, including vibrations and disorder, without fitting a thermodynamic model by hand.
field: materials
tags:
- phase-diagrams
- free-energy
- machine-learned-potentials
- molecular-dynamics
- alloys
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: The phase diagram of a new alloy could come straight from atomic simulations at high temperature, so the first map of a new metal mixture would not depend on any fitted thermodynamic database.
target:
- metric: Liquidus and solidus temperatures for 10 binary metal alloys against measured values, mean absolute error
  goal: ≤ 50 K
- metric: Predicted solubility limit of one solid phase at 1000 K against measured values, mean absolute error
  goal: ≤ 2 at. %
- metric: Wall time for one binary phase diagram with 20 composition points, one H100 GPU for the potential and one 64-core node for sampling
  goal: ≤ 96 h
compute: Molecular dynamics and free-energy sampling at many compositions and temperatures, roughly a few thousand GPU-hours per binary diagram, plus the cost of training the potential.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Runs the molecular dynamics and free-energy sampling needed for each composition.
- name: Materials Project
  url: https://materialsproject.org
  note: A public source of DFT data for pure metals and simple structures to train the potential.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A phase diagram is usually built by fitting a thermodynamic model to measured data and to a few quantum calculations. The fitting is slow, and its assumptions can hide what happens at high temperature, where vibrations and disordered arrangements matter most. A direct approach would compute the free energy of each phase from atomic simulations, using a potential that is accurate enough across the composition range.

This problem asks for a method that takes a machine-learned potential for a binary metal alloy and computes its phase diagram from free-energy calculations, with liquid and solid phases treated on equal terms. The diagram should reproduce measured liquidus and solidus temperatures, and the solubility limit of one solid phase.

The difficulty is cost. Each point needs well-converged free energies, and small errors in the free energy shift the phase boundary by a large temperature.

## Why it matters

Alloy developers and metallurgists need reliable phase diagrams for new mixtures, especially where no measured diagram exists. On day one they would compute the diagram of a candidate binary and use it to decide which compositions to cast and test.

## The benchmark

Status: **needed**.

Liquidus, solidus and solubility limits from measured binary phase diagrams in the literature are the external reference, for 10 binary alloys. The potential is trained on DFT with fixed settings, and a blind set of multicomponent structures is labelled after the code is frozen by the benchmark keepers. The held-out alloys and their measured boundaries are kept by the benchmark keepers. Reference hardware is one H100 GPU and one 64-core CPU node.

## What exists today

Phase diagrams from atomistic free-energy calculations have been computed for a few metal systems, and fitted CALPHAD models are the standard for industry. Atomistic calculations are costly and their accuracy depends on the potential, and few studies test the full diagram for many systems. A general, benchmarked method for binary diagrams from machine-learned free energies is not yet established.

## Where to start

Pick one binary alloy with a well-measured diagram and a suitable potential. Compute the free energies of the liquid and one solid phase at one composition, and check the convergence of the sampling. Find one liquidus point and compare it with the measured value. Add the solid solubility limit. Only then extend the calculation to more compositions and to the other alloys, recording the sampling error at every point.

## What counts

A solution meets the target if the liquidus, solidus and solubility goals hold on the held-out alloys within the time limit. Partial credit goes to a method that reproduces the liquidus of one binary alloy within 50 K, with its sampling error reported.
