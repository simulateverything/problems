---
id: fast-approximate-simulator-nonlinear-accuracy
title: An approximate simulator accurate to nonlinear scales
short: A fast simulator that stays accurate into the nonlinear regime, where clustering is strong, so it can stand in for full runs in many analyses.
field: cosmology
tags:
- approximate-simulator
- nonlinear
- gpu
- power-spectrum
- emulation
difficulty: 88
benchmark: needed
status: open
reviewed: false
unlocks: Analysis of nonlinear clustering could use cheap boxes at many cosmologies, which would make the full survey pipeline feasible.
target:
- metric: Matter power spectrum at k up to 1 (h/Mpc) vs a full N-body reference with the same initial conditions, measured on one H100 GPU
  goal: ≤ 1%
- metric: Halo mass function above 10¹³ solar masses vs a full N-body reference, measured on one H100 GPU
  goal: ≤ 3%
- metric: Wall time for a 1024³ particle box to z = 0, one H100 GPU, vs a full N-body run on the same card
  goal: ≤ 1/100 of the N-body time
- metric: Error across 20 test cosmologies not used in building the simulator, vs full references
  goal: ≤ 2% in every case for power spectrum
compute: A GPU cluster for building the simulator and its reference runs. Testing across many cosmologies needs a large set of full runs.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Approximate simulators are fast because they are rough. They work well on large scales, where the clustering is weak and simple rules hold. At small scales, the clustering becomes strong and the approximation breaks. Surveys need accuracy at those scales, because the galaxies they observe live there.

A simulator that reaches the nonlinear regime must handle strong clustering, the time steps near dense halos, and the mass assignment for halos. Each choice adds cost, and it is hard to tell which ones matter without a full run to compare against.

The ask: an approximate simulator on one GPU that matches full N-body power spectra up to 1 h/Mpc and halo masses above 10¹³ solar masses, across cosmologies not used in building it, at about one percent of the cost.

## Why it matters

Survey teams need simulations that cover the nonlinear scales of their data at many cosmologies. On day one, a team would run this simulator across a grid of models and use it to compute covariance matrices for their analysis.

## The benchmark

Status: **needed**.

The reference is a full N-body run from a validated code with the same initial conditions. Test cosmologies are chosen after the simulator is frozen, and seeds are fresh. The harness reports the power spectrum error up to 1 h/Mpc, the halo mass function error above 10¹³ solar masses, the worst case across test cosmologies, and the wall time on one H100 GPU against a full run on the same card.

## What exists today

Approximate simulators reach accuracy on large scales and for some halo statistics, and they are widely used. Their accuracy at nonlinear scales is typically a few percent or worse, depending on the set-up. Few tools are tested across many cosmologies with a published worst case. Learned surrogates reach good accuracy in narrow ranges, but their drift over long runs is not always reported.

## Where to start

Begin with an approximate simulator that is accurate at large scales, and find where its power spectrum leaves the reference. Add time steps and grid resolution near the nonlinear scale, and check each change against a full run. Tune the halo assignment on a training set of cosmologies, then test across held-out ones. Record the worst case, not only the average, at each stage.

## What counts

A solution meets the target when the power spectrum, halo, speed and worst-case lines are all met. Partial credit goes to a simulator that meets the power spectrum line up to 0.5 h/Mpc, or one that meets the speed line at a lower accuracy level that is stated in full.
