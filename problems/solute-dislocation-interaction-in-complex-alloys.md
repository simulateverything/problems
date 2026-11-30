---
id: solute-dislocation-interaction-in-complex-alloys
title: Fast solute-dislocation interaction for complex alloys
short: A quick way to compute how dissolved atoms in a mixed-metal alloy grip a moving dislocation and slow it down.
field: mechanics
tags:
- solute strengthening
- dislocations
- high-entropy alloys
- atomistic
- machine learning
difficulty: 78
benchmark: needed
status: open
reviewed: false
unlocks: Alloy designers could predict how strong a new multi-element alloy will be from its atomic structure, before casting it.
target:
- metric: Locking or unlocking force of a screw dislocation against density functional theory, on 40 held-out local compositions, mean absolute error
  goal: ≤ 0.1 eV/b equivalent, or ≤ 15 % of the reference force
- metric: Yield stress of a five-element alloy against measured values at 300 K, held out, relative error
  goal: ≤ 20 %
- metric: Time for one local-composition energy landscape, one 32-core CPU node
  goal: ≤ 5 min
compute: Reference energies need density functional theory on several thousand small cells, on a GPU or CPU cluster for weeks in total. The fitted model and the landscape calculation need a single node.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Runs the atomistic calculations of dislocation and solute energies once a suitable interatomic model is in hand.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a concentrated alloy, several different elements sit on the same crystal lattice in random arrangement. A dislocation moving through such a lattice meets a rough energy landscape. Each local arrangement of atoms pins it a little differently, which makes the alloy strong. Designing these alloys relies on predicting this effect, and it is hard because the number of possible local arrangements is huge.

Density functional theory is accurate for small cells, but it is too costly to scan all arrangements. Interatomic potentials are fast, but they are often not accurate for the mixed chemistry. Simple mean-field models ignore the local arrangements that matter most.

The task is a tool that computes the solute-dislocation interaction for a given local composition. It must agree with density functional theory on held-out arrangements and predict the yield stress of an alloy that has been measured.

## Why it matters

Alloy designers use solute-strengthening models to choose the composition of structural materials. A fast and reliable estimate would let them pick the most promising candidates for testing.

## The benchmark

Status: **needed**.

Reference data are density functional theory calculations of the energy of a screw dislocation in a series of small cells with different local compositions. Hold out 40 arrangements not used in fitting. Measured yield stresses from published tests of a five-element alloy at room temperature are the second check.

The harness compares predicted locking forces with the held-out density functional theory results, compares yield stress with measurement, and times one landscape on a 32-core CPU node.

## What exists today

Mean-field models give rough trends for solid-solution strengthening. Atomistic studies have computed solute-dislocation energies for a few alloy families, and machine-learned potentials for some of them exist. Accuracy for arbitrary five-element compositions is limited, and reliable predictions of yield stress have only been shown for a few systems.

## Where to start

Pick one alloy family with published density functional theory data and build a set of small cells with a screw dislocation and different local compositions. Fit a regression model on local descriptors, then test on held-out arrangements. Once the locking forces are accurate, pass them into a simple strengthening model and compare with one measured yield stress. Add the other alloys only after the first one passes.

## What counts

A tool that meets all three targets counts as a full solution. Partial credit is given for a model that meets the locking-force target on one alloy family, or that meets the yield stress target on one held-out five-element alloy.
