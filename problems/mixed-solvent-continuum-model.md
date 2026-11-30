---
id: mixed-solvent-continuum-model
title: A continuum solvation model for mixed and co-solvent systems
short: Extends the fast solvent model that chemists use to mixtures of solvents, so that predictions still hold when a reaction runs in a blend.
field: chemistry
tags:
- continuum-solvation
- solvent-mixtures
- cosolvent
- implicit-solvent
- quantum-chemistry
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Process chemists could predict reaction energies and equilibria in the mixed solvents they actually use, without measuring each blend first.
target:
- metric: Mean absolute error of solvation free energies in binary solvent mixtures vs measured values, held-out mixtures
  goal: ≤ 0.5 kcal/mol
- metric: Mean absolute error of solvent-dependent equilibrium constants vs measured values in mixtures, held-out systems
  goal: ≤ 0.3 log units
- metric: Wall time for one solvation calculation for a 40-atom molecule in a mixture, one 16-core CPU node
  goal: ≤ 30 min
compute: Uses the same quantum calculations as a standard continuum model, with a mixture description added. Cost is close to a single-solvent calculation.
starting_points:
- name: Psi4
  url: https://github.com/psi4/psi4
  note: Open-source quantum chemistry code with continuum solvation options to extend.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many reactions run in mixed solvents, such as water with an alcohol or a polar organic. The mixture can change rates and equilibria far more than either pure solvent does, and the composition often changes during the reaction.

Standard continuum models describe a single solvent with a dielectric constant. They do not describe a mixture well, because the local composition around a molecule can differ from the bulk, and that local mix is what matters.

The task is to extend a standard continuum model to binary and co-solvent mixtures, with its composition dependence tested on mixtures held out from fitting.

## Why it matters

Process and reaction chemists would use it on day one to predict how the outcome of a reaction shifts with solvent composition. It replaces a long series of trial runs in each blend.

## The benchmark

Status: **needed**.

Reference data are measured solvation free energies and equilibrium constants in binary solvent mixtures, from the published physical chemistry literature. The benchmark keepers hold out mixtures and solutes not used in fitting. The harness reports the errors on the stated CPU node.

## What exists today

Continuum models for pure solvents are standard and well validated. Mixture extensions exist in research work, and some codes offer simple mixing rules. Errors grow for strongly interacting mixtures, and few open tools are tested on held-out mixtures.

## Where to start

Begin with a single binary mixture, such as water with a common alcohol, where measured data are dense. Fit a mixing rule for the solvent model, then test on a second mixture held out from the fit. Compare with the simple linear mixing rule as a baseline. Report the mixture compositions where the model fails.

## What counts

Meets the target if the solvation and equilibrium lines both hold on held-out mixtures. Partial credit goes to a model that beats the linear baseline on held-out mixtures, even if it misses the target line.
