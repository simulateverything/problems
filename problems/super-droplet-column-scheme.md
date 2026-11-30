---
id: super-droplet-column-scheme
title: Super-droplet cloud physics that fits in one model column
short: A method that follows many cloud droplets as a smaller set of representative particles, fast enough to run in each column of a climate model.
field: climate
tags:
- super-droplets
- lagrangian microphysics
- cloud physics
- gpu
- column model
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Climate models could resolve droplet size spectra and rain formation without the bulk assumptions that now limit them.
target:
- metric: Droplet size spectrum and rain rate in a 2D cloud case, against a bin-resolved reference (relative error)
  goal: ≤ 10 %
- metric: Wall time per simulated hour for 10⁴ grid columns, one H100 GPU
  goal: ≤ 1 min
- metric: Water mass conservation over 10 simulated days, relative to the initial water content
  goal: Exact to ≤ 10⁻⁸
compute: Tens of GPU-days of development and testing. Each test case needs a few GPU-hours for the bin reference.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A cloud contains millions of droplets of different sizes. Tracking each one is the most faithful way to predict when they rain out. Bin schemes sort droplets by size and are accurate but costly. Bulk schemes track only a few numbers, and they are cheap but make strong assumptions about the spectrum.

Super-droplet methods sit between the two. Each simulated particle stands for many real droplets, and the particles move, grow and collide in a way that keeps the physics right on average. They have been used in cloud-scale research models, but not yet in a form that fits the budget of a climate model.

This problem asks for a super-droplet scheme that is fast enough to run in every column of a climate model, conserves water, and matches a bin reference on rain formation.

## Why it matters

Cloud physicists and climate modellers would use it on day one to test whether bulk rain schemes miss important effects in clouds. A column-ready version would let climate models use a more physical treatment of droplets without a large increase in cost.

## The benchmark

Status: **needed**.

The reference is a bin-resolved cloud microphysics code run on a set of 2D cloud cases, with different aerosol loads, updrafts and wind shears. Some cases are generated after the method is frozen and held back by the benchmark keepers. The harness reports the spectrum error, the rain rate error, the conservation error and the wall time on one H100 GPU for 10⁴ columns.

## What exists today

The super-droplet method is published and has been used in research cloud models. Its implementations are mostly for large-eddy simulations of single clouds, and they are not tuned for the cost limits of climate models. Bulk schemes remain the standard. Bin schemes are the accuracy reference but are too costly for global runs.

## Where to start

Start with a small implementation of the super-droplet method and check it against a bin code on a single warm-rain case. Measure how many super-droplets are needed for the spectrum to converge. Then reduce the number per column and test how much accuracy is lost. Use the GPU for the collision step, which dominates the cost, and keep the data layout simple. Check conservation at every step.

## What counts

Meets the target if all three lines pass on held-out cases. Partial credit for a scheme that passes the conservation line and matches the spectrum on a standard case, or one that is correct but misses the time goal by up to ten times.
