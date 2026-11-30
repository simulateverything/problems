---
id: agb-s-process-yields-presolar-calibration
title: AGB s-process yield model calibrated to presolar grain data
short: A fast model of slow neutron capture in old, giant stars, tuned to isotope ratios measured in tiny grains that formed in their winds.
field: astrophysics
tags:
- s-process
- agb stars
- presolar grains
- nucleosynthesis
- calibration
difficulty: 65
benchmark: needed
status: open
reviewed: false
unlocks: Galactic chemical models could use a physically grounded s-process yield set, and researchers could test how mixing inside giant stars changes the elements they make.
target:
- metric: Mean absolute error in log10 isotope ratio versus measured presolar grain ratios, for isotopes of Sr, Ba and Nd, on a held-out set of grains
  goal: ≤ 0.3 dex
- metric: Wall time for a yield set over a grid of 100 stellar masses and metallicities, one 64-core CPU node
  goal: ≤ 6 hours
- metric: Agreement with a full stellar-model s-process run for three test cases, mean log error in yield
  goal: ≤ 0.2 dex
compute: A full yield grid needs hundreds of stellar model runs with a network step each, which is a CPU cluster job of a few days. Calibration adds a modest sampling step.
starting_points:
- name: MESA
  url: https://docs.mesastar.org
  note: A public stellar evolution code that can model the thermal pulses and mixing in asymptotic giant branch stars.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Half of the elements heavier than iron are made by slow neutron capture in giant stars near the end of their lives, in a process called the s-process. These stars mix material from the inside to the surface, and the amount of mixing controls the pattern of elements that is released.

Models of this process depend on uncertain mixing and on the rates of many reactions. Their predictions for the same star can differ by large factors, so it is hard to say which assumptions are right. Some tiny grains that formed in these stars' winds have kept isotope ratios that can be measured in the lab.

The problem asks for a fast s-process yield model that is calibrated against these grain measurements and that reproduces full stellar-model runs in test cases. It must state the calibration parameters and show how strongly they move the yields.

## Why it matters

Galactic chemists need s-process yields to model the build-up of barium and related elements over time. Stellar modellers use the same yields to test mixing prescriptions. A fast, calibrated model lets them run many stellar masses and metallicities.

## The benchmark

Status: **needed**.

Reference ratios come from published measurements of presolar grains. The benchmark keepers hold back a set of grains, chosen after the model is frozen, that the calibration never sees. Test cases are full stellar-model s-process runs at three conditions. The harness reports the log error on the held-out grains, the agreement on the test cases, and the time on the stated CPU node.

## What exists today

Detailed stellar models can reproduce many s-process features, but they are slow and their results depend on mixing assumptions that are not well constrained. Simpler parametric models are used widely in galactic chemistry, and they can match the solar pattern with suitable choices. Calibration against presolar grain data has been done in some studies, but few have tested the result on withheld grains.

## Where to start

Choose a small set of mixing and neutron-exposure parameters and build a grid of full stellar runs over the range of stellar mass and metallicity. Use a simple network for the s-process in each run and record the yields. Fit a surrogate to the grid and calibrate it against the grain ratios, keeping a held-out set. Test the surrogate against full runs at conditions not in the grid. Publish the parameter table and the surrogate with its calibration error.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a surrogate that meets the accuracy line for one element group, and to a calibration that is validated on withheld grains.
