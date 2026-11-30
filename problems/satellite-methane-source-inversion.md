---
id: satellite-methane-source-inversion
title: Inferring methane sources from satellite column data
short: A method that works backwards from satellite methane measurements to estimate where the gas comes from, with honest error bars.
field: climate
tags:
- methane
- inverse modeling
- satellite
- atmospheric transport
- data assimilation
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Methane monitoring could update each month, with regional emission estimates that carry honest uncertainty.
target:
- metric: Column CH₄ at held-out ground-based stations, bias of the posterior model
  goal: ≤ 5 ppb
- metric: Column CH₄ at held-out ground-based stations, RMSE of the posterior model
  goal: ≤ 10 ppb
- metric: Share of held-out stations inside the 95% posterior interval
  goal: ≥ 90% and ≤ 98%
- metric: Wall time for one year of global inversion, one 64-core CPU node
  goal: ≤ 1 day
compute: Transport model runs for each source region, and many inversion iterations. A few hundred CPU-hours per year of data.
starting_points:
- name: GEOS-Chem
  url: https://github.com/geoschem/geos-chem
  note: An open atmospheric chemistry and transport model, used as the forward model in many inversions.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Satellites measure the methane column above the whole planet, but they do not say which sources emitted it. An inversion works backwards. It combines a prior guess of emissions, a transport model that moves the gas through the air, and the satellite data, to estimate the emissions that best explain what was seen.

The result depends on three things: the transport model, the prior, and how the errors are described. Transport errors are large, and are often treated too lightly. Inversions also tend to pick up biases from the satellite retrieval itself.

This problem asks for an inversion code that estimates regional methane sources from satellite data, is checked against ground-based stations held out of the analysis, and reports an uncertainty that covers the transport errors as well.

## Why it matters

Governments and companies use regional methane estimates to find leaks and track progress on emissions. An open inversion code lets others rerun the estimate with new data and new priors, and see how far the answer moves.

## The benchmark

Status: **needed**.

Ground-based column measurements from the public TCCON database are held out of the inversion, and used only to check the posterior concentrations the model predicts at those sites. The forward model and its settings are fixed before testing. The benchmark keepers add a later period of stations after the code is frozen.

The harness reports bias and RMSE at held-out stations, the fraction of stations inside the posterior interval, and the runtime for one year of global inversion on one 64-core CPU node.

## What exists today

Inversions based on GEOS-Chem and similar transport models are standard in methane research. They are usually run at coarse resolution, with prior source maps and a Bayesian update. Results differ between research groups, largely because of transport errors and prior choices. Methods that scale to many years and report uncertainty that covers transport are known, but they are costly to run and hard to reproduce.

## Where to start

Use a coarse transport model and a simple prior to build a working inversion for one region and one year. Check the posterior against held-out stations. Add a transport error term to the uncertainty, and test how the interval width changes. Move to a global grid once the regional version passes. Keep the forward model and the inversion code separate, so each part can be checked.

## What counts

Meeting all four targets is a full solution. An inversion that meets the accuracy targets but not the coverage target earns partial credit for the accuracy targets.
