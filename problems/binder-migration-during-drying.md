---
id: binder-migration-during-drying
title: Binder migration to the surface of a drying battery electrode
short: A simulator that predicts where the binder ends up in a battery electrode as the solvent evaporates.
field: energy
tags:
- drying
- binder migration
- coating
- battery electrodes
- multiphase flow
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Process engineers could tune drying temperature and airflow to keep binder evenly spread, which keeps the electrode bonded and its performance uniform.
target:
- metric: Binder concentration profile through the electrode thickness, compared with a fine-grid coupled reference simulation; L2 error relative to the reference range
  goal: ≤ 5%
- metric: Final binder fraction at the electrode surface on 15 held-out drying conditions; mean absolute error
  goal: ≤ 1 percentage point
- metric: Wall time for one 100 µm electrode, 10-minute drying simulation, one 32-core CPU node
  goal: ≤ 15 min
compute: A few CPU-months to build and validate the coupled model. Each drying run needs a 32-core node for a few minutes to an hour.
starting_points:
- name: OpenFOAM
  url: https://openfoam.org
  note: Open finite-volume code that can be extended with custom transport and evaporation models.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

After coating, a battery electrode is dried to remove the solvent. As the liquid leaves from the top, it carries dissolved and fine binder with it, so binder can build up near the surface. This changes how well the electrode sticks to the current collector and how evenly lithium can enter it. The process depends on drying temperature, airflow and the binder's solubility, and the physics couples liquid flow, evaporation and particle transport.

The problem is to write a model of this drying process that predicts the binder profile through the electrode thickness and its final value at the surface. It should respond correctly to changes in temperature, airflow and solvent choice.

A working tool would let a coating line be tuned in advance, and would point out which drying settings cause binder to move the most.

## Why it matters

Coating engineers choose drying settings for each new electrode recipe. On day one, an engineer would run a set of drying profiles, see which ones move the binder towards the surface, and change the oven zones before the line is restarted.

## The benchmark

Status: **needed**.

Reference profiles come from a fine-grid coupled simulation using a fixed open multiphase code, run on a held-out set of 15 drying conditions chosen and kept by the benchmark keepers. Those conditions are not used when the model is fitted. The harness compares full profiles and final surface binder fractions, and measures run time on one 32-core CPU node.

## What exists today

Drying models for electrodes exist in several research codes and in commercial battery-design packages. Most are one-dimensional or use simplified binder transport, and they are often validated on a single recipe. Published comparisons of binder distribution are sparse, so it is hard to say how well these models hold across recipes and drying profiles.

## Where to start

Start from a one-dimensional drying model with a moving evaporation front and add binder transport with a simple convective term. Fit the transport coefficient against a fine-grid reference on a few conditions, then test on the held-out set. Check mass balance at every step. If the one-dimensional model fails near the surface, add a skin layer model before adding more physics.

## What counts

A submission meets the target if all three lines are met on the held-out drying conditions. Partial credit goes to a one-dimensional model that meets the profile line, and to a mass-conserving coupled model that others can rerun on a new recipe.
