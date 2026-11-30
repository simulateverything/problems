---
id: gpu-gas-optics-radiation
title: A GPU port of a fast gas-absorption radiation code
short: A faster version of a widely used code that works out how gases and clouds absorb and emit light, so that it can run on a graphics card.
field: climate
tags:
- radiative transfer
- correlated-k
- gpu
- gas optics
- climate models
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Models could run radiation more often, which makes the sunlight and heat they see closer to the real atmosphere.
target:
- metric: Heating rates and fluxes at the top and bottom of the atmosphere, against the original CPU code on hidden atmospheric profiles (relative error)
  goal: ≤ 0.1 %
- metric: Wall time for 10⁶ atmospheric columns with 60 layers, one H100 GPU
  goal: ≤ 10 s
- metric: Results on a GPU and on a CPU for the same inputs, difference in fluxes (pass or fail)
  goal: Pass within 10⁻⁶ relative
compute: A few GPU-months of engineering. Validation takes a few GPU-hours on the test profiles.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Sunlight and infrared radiation warm and cool the atmosphere, and they drive most of the climate's energy budget. To work them out, a model must add up absorption by many gases over many spectral bands, for every layer of every column. This is one of the most expensive parts of a climate model.

Fast codes use correlated-k tables, which group the spectrum into a few hundred values of absorption. The codes are accurate for typical atmospheres, but they are written for CPUs. Models often call them less often than they would like, which makes the sky and the heating less up to date.

This problem asks for a GPU version of such a radiation code. It should match the original on hidden atmospheric profiles to a tenth of a percent, produce the same fluxes on a CPU and a GPU, and run a large batch of columns in seconds.

## Why it matters

Climate and weather model developers would use it on day one to run radiation at a higher frequency or on finer grids without a large increase in cost. Radiation is one of the costliest parts of the model when it runs on a GPU-based machine.

## The benchmark

Status: **needed**.

The reference is the original CPU code run on a set of atmospheric profiles drawn from reanalysis and model output, with a range of gas amounts, cloud and surface conditions. Some profiles are held back: the benchmark keepers generate a hidden set after the port is frozen. The harness reports the flux errors on the hidden set, the CPU and GPU difference and the wall time for 10⁶ columns on one H100 GPU.

## What exists today

The original correlated-k codes are accurate and widely used in climate and weather models. They run on CPUs and have some GPU ports for parts of the work. A complete open port that is fully tested against the original is not common. Radiation is often run less often than the model's dynamics because of its cost.

## Where to start

Profile the original code and find the gas optics step, which is the largest cost. Port that step first and check it against the CPU output on a few profiles. Then port the two-stream solver. Store the absorption tables in a layout that suits the GPU memory, and avoid host-device copies in the time loop. Use a fixed order of summation so that CPU and GPU agree.

## What counts

Meets the target if all three lines pass on the hidden set. Partial credit for a port that matches the original on standard profiles and passes the agreement line, or one that is accurate but misses the time goal by up to ten times.
