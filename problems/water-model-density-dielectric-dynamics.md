---
id: water-model-density-dielectric-dynamics
title: A water model that gets density, dielectric and dynamics right together
short: A simple model of water for simulations that reproduces its density, its electrical response and how fast its molecules move, all at once.
field: biology
tags:
- water model
- force field
- dielectric constant
- density
- molecular dynamics
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Protein and ligand simulations would stop depending on one water model being good at one property and poor at others.
target:
- metric: Density at 298 K and 1 atm, vs experiment
  goal: error ≤ 0.5%
- metric: Static dielectric constant at 298 K, vs experiment
  goal: error ≤ 3%
- metric: Self-diffusion coefficient at 298 K, vs experiment
  goal: error ≤ 5%
- metric: Hydration free energy of 15 small neutral solutes, vs experiment, same water model
  goal: MAE ≤ 0.3 kcal/mol
- metric: Wall time for a 10 ns water-box simulation, one H100 GPU, 2,000 water molecules
  goal: ≤ 1 h
compute: Fitting needs a few hundred simulations of water boxes on a few GPUs, plus a set of solute free energy runs.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: Runs the water boxes and solute free energy tests.
- name: GROMACS
  url: https://github.com/gromacs/gromacs
  note: A second engine for testing transfer across codes.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Almost every biomolecular simulation runs in water, and the water model sets many results. Common models are fast, and they reproduce some properties well, but they often miss others, such as the electrical response that drives ion and protein behaviour. A model that is good for density can be poor for dielectric response, and the reverse.

The difficulty is that the properties are linked. Changing one term to improve the dielectric constant can shift the density or the diffusion, and the fit has to balance them. Solute tests add another check, since a water model that fails for small molecules will also fail in a pocket.

The task is to fit an open water model that matches density, dielectric constant, diffusion and small-solute hydration at the same time, and that runs at a normal cost in standard codes.

## Why it matters

Anyone who runs biomolecular simulations in explicit water, including drug binding and protein folding groups. They use it on day one as the default water model, rather than choosing a model that is good for one property and poor for others.

## The benchmark

Status: **needed**.

Use experimental densities, dielectric constants, diffusion coefficients and hydration free energies as the references. Hold out the solute set and a temperature other than the fitting temperature, and check the model there. Run the water boxes with a fixed protocol, and report each property against experiment. Time a 10 ns run for 2,000 water molecules on one H100.

## What exists today

Common rigid water models reproduce some water properties well and others poorly, and several improved models have been published. Each usually leaves some property off, and the choice is often a trade-off between cost and accuracy. A water model that matches all the listed properties together, and is checked on held-out solutes and temperatures, is not yet established.

## Where to start

Start with a standard rigid model and measure all the properties to see which are off. Fit the charge and geometry terms to density and dielectric together, with diffusion as a check. Then test on held-out solutes and at a second temperature. Document the fit and the test results, so the model can be reproduced in both engines.

## What counts

Meeting all targets earns full credit. Partial credit goes to a model that meets the density and dielectric targets while staying within 10% on diffusion, even if the solute hydration target is missed.
