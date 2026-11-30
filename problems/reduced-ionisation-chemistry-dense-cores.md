---
id: reduced-ionisation-chemistry-dense-cores
title: Reduced ionisation chemistry for dense cores in magnetic simulations
short: A short chemical model that tracks how many charged particles a dense gas cloud contains, which controls how its magnetic field couples to the gas.
field: astrophysics
tags:
- ionisation
- chemistry
- non-ideal mhd
- dense cores
- magnetic fields
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Simulations of collapsing cores could include the correct level of field-gas coupling in every cell, which decides whether a disk forms and how big it becomes.
target:
- metric: Electron and ion fractions versus a full chemical network at matched densities, temperatures and cosmic-ray rates, on a held-out set of conditions, maximum relative error
  goal: ≤ 10 %
- metric: Evaluation time per cell, one CPU core
  goal: ≤ 10 µs
- metric: Licence of the code
  goal: OSI-approved licence, builds from source
compute: Building the reduced model needs a few full chemical network runs on a laptop. Checking it needs a set of such runs on a CPU node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a dense, cold core, the gas is almost neutral, and only a small number of electrons and ions carry charge. Magnetic fields are tied to charged particles, so the number of these particles decides how well the field drags the neutral gas along. This sets whether a field can slow the rotation of a collapsing core and so affects the size of the disk that forms.

Full chemical networks track hundreds of species and are too slow to run in every cell of a collapse simulation. Simple fixed ionisation fractions ignore the dependence on density and on cosmic rays, which can change the answer by large factors.

The problem asks for a reduced chemical model that gives the ionisation fraction across the range of densities in a core, accurately enough to set the field-gas coupling. It must be tested on conditions it was not built for.

## Why it matters

Star-formation theorists use these fractions to decide how strongly magnetic fields brake collapsing cores. The result feeds into predictions of disk size and of how often binaries form.

## The benchmark

Status: **needed**.

Reference abundances come from full chemical network runs at matched conditions, using public reaction data. A set of densities, temperatures and cosmic-ray rates is held back by the benchmark keepers, chosen after the reduced model is frozen. The harness reports the maximum relative error on that set and the evaluation time on the stated CPU core.

## What exists today

Full chemical networks give accurate ionisation fractions but are slow for simulations. Reduced networks with a few species are used in many codes, and they capture the main dependence on density. Their accuracy at very high density and low cosmic-ray rates is less well tested, and differences between codes are common.

## Where to start

Run a full chemical network over a grid of density, temperature and cosmic-ray rate, and record the charged species. Identify the species and reactions that control the electron fraction, and build a reduced network from them. Check the reduced model against the full network on held-back conditions, and report where it fails. Publish the reduced network and the code.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a reduced model that meets the accuracy line over one density range, and to a documented list of conditions where it fails.
