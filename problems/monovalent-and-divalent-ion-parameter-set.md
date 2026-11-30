---
id: monovalent-and-divalent-ion-parameter-set
title: Ion parameters that match hydration and ion pairing for biology
short: A set of simulation parameters for sodium, potassium, calcium and magnesium ions that reproduce how they hold water and bind to proteins.
field: biology
tags:
- ion parameters
- force field
- hydration
- calcium
- magnesium
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Simulations of channels, pumps and enzymes that need calcium or magnesium would stop depending on ion settings chosen by trial and error.
target:
- metric: Hydration free energy vs experiment, Na⁺, K⁺, Ca²⁺, Mg²⁺, and Cl⁻, same water model
  goal: error ≤ 1 kcal/mol for each ion
- metric: Ion-pair and ion-carboxylate binding free energy vs experiment, 10 held-out pairs
  goal: error ≤ 1 kcal/mol
- metric: Ion-oxygen distance in the first hydration shell vs X-ray or neutron data, same ions
  goal: ≤ 0.05 Å
- metric: Licence
  goal: OSI-approved, parameters and scripts public
compute: Simulations of a few hundred ion-water systems, plus free energy runs on a few GPUs. A few GPU-days in total.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: Runs the ion-water and ion-pair simulations.
- name: GROMACS
  url: https://github.com/gromacs/gromacs
  note: A second engine for checking that the parameters transfer.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Ions such as calcium and magnesium carry much of the signalling and catalysis in cells. In simulations, their behaviour depends on a small set of parameters, and common sets often get hydration or ion pairing wrong. A calcium that binds too weakly to a carboxylate, or that holds water too loosely, changes the protein it sits in.

The fit is delicate. Matching one property can spoil another, and the parameters must work with the water model and the protein force field together. Divalent ions are the hardest, because their charge density is high and they are sensitive to the water around them.

The task is to fit an open set of ion parameters that matches hydration free energies, ion pairing and hydration structure, and that works with common water models.

## Why it matters

Structural biologists who simulate channels, pumps and enzymes with bound metals. They use it on day one to set up a run with calcium or magnesium that behaves as the experiments suggest.

## The benchmark

Status: **needed**.

Use experimental hydration free energies, ion-pair binding constants and hydration structure data as the references. Hold out a set of ion pairs and ion-water properties that were not used to fit the parameters. Run each ion in water with a fixed water model, and compare to the references. Report the error for each property and each ion.

## What exists today

Ion parameter sets are widely used, and several versions have been published for the common water models. Divalent ions often remain the weak point, with some sets binding ions to carboxylates too strongly or too weakly. A single set that matches hydration and pairing for all four common ions, checked on held-out data, is less common.

## Where to start

Begin with an existing published set and measure its errors on the held-out properties. Refit the Lennard-Jones and charge terms for the divalent ions against hydration free energies first. Check ion-pair binding next, and watch for trade-offs. Document which water model each set was fitted with, since the best answer changes with the water model.

## What counts

Meeting all targets earns full credit. Partial credit goes to a set that meets the hydration target for all four ions, even if the ion-pair target is missed.
