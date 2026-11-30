---
id: xray-gas-fraction-comparison-pipeline
title: A pipeline for comparing simulated gas fractions with X-ray data
short: A software pipeline that takes simulated halos and compares their hot gas fractions with public X-ray cluster measurements, using the same selection and aperture.
field: cosmology
tags:
- x-ray
- gas-fraction
- galaxy-clusters
- pipeline
- comparison
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Feedback models could be checked against cluster X-ray data in one step, which would make model comparisons fair across groups.
target:
- metric: Gas fraction in halos above 10¹⁴ solar masses, pipeline output vs a hand-checked reference on the same halos, measured on one 64-core CPU node
  goal: ≤ 1% difference
- metric: Time to process 10⁴ simulated halos, one 64-core CPU node
  goal: ≤ 10 min
- metric: Output identical to the reference for a fixed set of halos, pass/fail
  goal: 'pass: identical'
compute: A CPU node for the pipeline runs. The cost is small compared with the simulations that feed it.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Comparing a simulation with X-ray data is easy to get wrong. The gas fraction depends on the aperture, the mass definition, and the way the cluster was selected. A simulation that uses a different aperture from the observation can look wrong for reasons that have nothing to do with the physics.

A pipeline that applies the same aperture, mass definition and selection to simulated halos makes comparisons fair. It must also keep track of the uncertainties in the observations, so that the comparison shows where a model is excluded and where it is not.

The ask: a pipeline that turns simulated halos into the same gas fraction measure used by X-ray surveys, with the matching checked against a reference on fixed halos and run time that fits a standard analysis.

## Why it matters

Feedback groups need to compare their models with cluster data in a consistent way. On day one, a team would run the pipeline on a set of simulations and produce the gas fraction plot for a paper.

## The benchmark

Status: **needed**.

The reference is a hand-checked calculation on the same halos, following the observational definitions in the published cluster papers. Test halos are held out: they come from simulation outputs chosen after the pipeline is frozen. The harness reports the gas fraction difference against the reference, the processing time for 10⁴ halos on one 64-core CPU node, and whether the output is identical for a fixed set of halos.

## What exists today

Many groups write their own comparisons, and the definitions of aperture and mass differ between papers. Public scripts exist for some cluster measurements, but they are not always tied to simulation outputs. Careful comparisons of model and data are common, but a shared, tested pipeline is less common.

## Where to start

Collect the definitions used in a published cluster X-ray gas fraction study, including the aperture and mass choice. Write a pipeline that applies these to simulated halos. Check its output on a few halos by hand, then on a fixed set of 10⁴ halos. Add a test that fails if the output changes, so that later changes are caught. Document each choice in the code.

## What counts

A solution meets the target when the agreement, speed and identical-output lines are all met. Partial credit goes to a pipeline that meets the agreement line on a small set of halos, or one that meets the speed line with a clear note on the definitions used.
