---
id: gpu-bin-droplet-growth
title: A GPU solver for droplet growth in clouds, bin by bin
short: A fast, accurate way to follow how billions of cloud droplets grow, sorted into size bins, on a graphics card.
field: climate
tags:
- cloud microphysics
- bin scheme
- gpu
- droplets
- coagulation
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Cloud models could check their simple droplet schemes against a detailed reference that runs in minutes, not days.
target:
- metric: Droplet size distribution after 1 hour of growth, against a converged CPU bin code (L1 error of the number distribution)
  goal: ≤ 1 %
- metric: Wall time for a 1000-bin, 1-hour box run, one H100 GPU
  goal: ≤ 10 s
- metric: Water mass conservation, against the initial water content
  goal: Drift ≤ 10⁻⁶ per simulated hour
compute: A few GPU-months of development, then seconds to minutes per run. The reference is a CPU bin code run once on each test case.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Clouds are made of droplets a few ten-thousandths of a centimetre across. As they bump into each other they merge, and the largest grow big enough to fall as drizzle or rain. The size of every droplet decides when this happens.

The most detailed way to track this is a bin scheme. It sorts droplets into many size bins and works out how much water moves between bins at each time step. The method is accurate but slow, because the number of bin pairs grows fast. So it is used mostly in research, and climate models use simpler shortcuts.

This problem asks for a bin microphysics solver written for graphics cards. It should match a trusted slow code to within a percent, conserve water, and run fast enough to serve as a reference inside other tests.

## Why it matters

Researchers who study cloud physics, and teams building faster cloud schemes, use bin solvers as the reference answer. A fast version lets them test a simple scheme against a detailed one on every run, not once per project. On day one they would use it to check their own droplet growth recipes.

## The benchmark

Status: **needed**.

The reference is a converged CPU bin code run on a set of standard initial conditions: different aerosol loads, updraft speeds and humidities. These cases are generated once and frozen before the solver is written. Submissions are scored on a hidden set of conditions the team never sees, drawn from the same ranges and generated after the code is frozen. The harness runs each case on one H100 GPU and reports the distribution error, the water budget drift and the wall time.

## What exists today

Several research codes solve droplet growth with bin methods on CPUs, and some have been partly ported to GPUs. They work well, but the bin count and time step are usually tuned by hand for each case. Public, well-tested GPU versions are scarce. Bin methods are rarely used inside full cloud models because of their cost.

## Where to start

Start from a trusted CPU bin code and reproduce its output exactly for one simple case before changing anything. Use a fixed mass grid first, then try an adaptive one. Compute the collision kernel once and reuse it across steps. Check water conservation at every step, not only at the end. Use single precision for most of the work if the error budget allows, and double precision for the mass sums.

## What counts

Meets the target if all three lines pass on the held-out conditions. Partial credit for a solver that matches the reference on the standard cases, or one that is correct but within ten times the time goal.
