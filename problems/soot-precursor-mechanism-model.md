---
id: soot-precursor-mechanism-model
title: Predicting soot precursors from a flame chemistry model
short: Predicts the large hydrocarbon molecules that grow into soot in a flame, which decides how much soot a fuel makes and how much it pollutes.
field: chemistry
tags:
- soot
- combustion
- pah
- kinetics
- particulates
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Engine and burner designers could compare fuels for soot formation before testing, and see which steps in the chemistry make soot.
target:
- metric: Mean absolute error in log10 of measured soot precursor concentrations (for example, benzene and naphthalene) in held-out flames
  goal: ≤ 0.5 log units
- metric: Soot volume fraction vs measured values for held-out flames, after the same normalisation
  goal: ≤ 30% relative error
- metric: Wall time for one premixed flame simulation with soot precursors, one 16-core CPU node
  goal: ≤ 1 day
compute: A flame simulation with a large set of aromatic species and their reactions takes hours to a day on a CPU node. Mechanism development requires many runs.
starting_points:
- name: Cantera
  url: https://github.com/Cantera/cantera
  note: Open-source kinetics toolkit for flame simulations with large species sets.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Soot is the black particulate that forms in flames and in engines. It harms health and climate, and it limits how clean an engine can be. Soot starts from small hydrocarbon molecules that grow into large aromatic ones, called precursors, and then form particles.

Modelling this growth needs a chemical mechanism with a large set of aromatic species and reactions, and many of those rates are poorly known. The predictions can be very sensitive to a few steps.

The task is to build a soot precursor model that predicts measured precursor concentrations and soot amounts in held-out flames, with error stated and sensitivity to uncertain steps reported.

## Why it matters

Engine developers and burner designers would use it on day one to compare fuels for soot. It shows which fuel blends reduce soot and which steps in the chemistry need better data.

## The benchmark

Status: **needed**.

Reference data are measured soot precursor concentrations and soot volume fractions from published flame experiments. The benchmark keepers hold out flames and fuels not used in tuning the mechanism. The harness reports precursor and soot errors on held-out flames and the run time on the stated CPU node.

## What exists today

Detailed soot mechanisms exist and are used in research. They reproduce some flames well and miss others, and their predictions are sensitive to many uncertain rates. Few models are open, and there is little standard testing on held-out flames.

## Where to start

Start with a simple premixed flame with well-measured precursors. Use an existing aromatic mechanism and check the precursor concentrations. Run a sensitivity study to find the steps that dominate soot. Then test on a flame held out from tuning. Keep the flame conditions and the normalisation fixed, and report which species are missed.

## What counts

Meets the target if the precursor, soot and timing lines all hold on held-out flames. Partial credit goes to a model that gets the precursor concentrations right for one fuel, with the fuel named.
