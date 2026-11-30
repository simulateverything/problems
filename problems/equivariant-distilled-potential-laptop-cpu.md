---
id: equivariant-distilled-potential-laptop-cpu
title: Compact distilled learned potential for laptop-scale molecular dynamics
short: A small learned model, trained to copy a large one, that runs molecular dynamics on a laptop while keeping most of the accuracy.
field: chemistry
tags:
- distillation
- machine learning potential
- molecular dynamics
- laptop
- model compression
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Long molecular dynamics of molecules with quantum-level accuracy could run on a laptop, so that small groups do not need a GPU cluster.
target:
- metric: Mean absolute error in energies versus the large teacher model and versus CCSD(T) on held-out geometries of organic molecules up to 40 atoms
  goal: ≤ 1 kcal/mol versus CCSD(T)
- metric: Time per molecular dynamics step for a 40-atom molecule, one laptop CPU core set, versus the teacher model on the same machine
  goal: ≤ 0.02 s per step, and at least 10 times faster than the teacher
- metric: Energy conservation drift in a 1 ns microcanonical run of a 40-atom molecule, held-out molecule
  goal: ≤ 0.05 kcal/mol per atom over 1 ns
compute: A few GPU-weeks to train the teacher and the compact model. The final model runs on a laptop.
starting_points:
- name: MACE
  url: https://github.com/ACEsuit/mace
  note: Open equivariant learned potential framework, a source of a strong teacher model.
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library for running the dynamics and measuring energy drift.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The most accurate learned potentials are large, and running them for long dynamics needs a GPU. A smaller model is faster but usually loses accuracy. Distillation trains the small model to copy the predictions of the large one, so that some of the accuracy carries over to a model that is cheap to run.

The problem is to build a compact learned potential for organic molecules that runs molecular dynamics on a laptop at a useful speed while keeping its errors close to those of the large model. The compact model must also conserve energy in long runs, since drift would make the dynamics meaningless even when the energies look good.

A laptop-scale model would let a small group run quantum-level dynamics for its own molecules.

## Why it matters

Academic groups without a GPU cluster often want to simulate their own molecules, such as a catalyst or a drug candidate, for nanoseconds. On day one, a student could run a month of dynamics on a laptop and compare the results with a measured property.

## The benchmark

Status: **needed**.

Reference values are coupled cluster energies on held-out geometries generated before the compact model is frozen, and predictions from the large teacher model. A held-out set of molecules is chosen once by the benchmark keepers. The harness reports the errors against coupled cluster and the teacher, times one dynamics step on a laptop, and measures energy drift in a one-nanosecond run.

## What exists today

Compact learned potentials exist and run quickly on CPUs, but their accuracy is usually below that of the large models they are built from. Distillation has been used for some learned potentials, with mixed results on held-out chemistry. Energy drift is rarely reported in detail for compact models.

## Where to start

Train a large model on coupled cluster data for small organic molecules. Then train a compact model on the teacher's energies and forces over a training set of geometries, and measure the gap on held-out molecules. Reduce the size of the compact model until the speed target is met, and watch the error at each step. Test energy conservation in a short run before the long one.

## What counts

A submission meets the target if held-out errors are at or below 1 kcal/mol, the compact model runs a 40-atom step in 0.02 seconds or less on a laptop and is at least 10 times faster than the teacher, and energy drift stays within 0.05 kcal/mol per atom over a nanosecond. Partial credit goes to a compact model that meets the speed target and to a drift test on a single molecule.
