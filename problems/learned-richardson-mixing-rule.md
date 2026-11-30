---
id: learned-richardson-mixing-rule
title: A learned rule for mixing in the ocean's upper layers
short: A trained rule for how strongly turbulence mixes the upper ocean, which depends on how the currents and density change with depth.
field: climate
tags:
- vertical mixing
- richardson number
- ocean boundary layer
- machine learning
- turbulence closure
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Ocean models could mix the upper layers in line with turbulence-resolving simulations, rather than with a fixed set of thresholds.
target:
- metric: Vertical eddy diffusivity profiles against large-eddy simulation references on hidden cases (RMS error of the log of diffusivity)
  goal: ≤ 0.5
- metric: Mixed layer depth in a one-dimensional test with wind and cooling, against the reference (absolute error)
  goal: ≤ 5 m
- metric: Cost per column compared with the standard vertical mixing scheme, one 64-core CPU node
  goal: ≤ 1.3 times the standard cost
compute: A few GPU-days to fit on large-eddy data. One-dimensional tests run on a laptop.
starting_points:
- name: GOTM
  url: https://gotm.net
  note: A one-dimensional mixing model where a learned rule can be swapped in and tested quickly.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In the upper ocean, turbulence mixes heat, salt and momentum from the surface down. How strongly it does so depends on how fast the currents change with depth, and on how stable the water column is. The ratio of these two effects is called the Richardson number.

Ocean models use vertical mixing schemes that switch on and off at set thresholds of this ratio. The switches are tuned to observations, and they produce abrupt changes in the mixed layer. Small changes in the rules can alter the sea surface temperature and the depth of the warm layer.

This problem asks for a learned mixing rule that gives smooth and physical diffusivity profiles. It should match large-eddy references on hidden cases and produce a realistic mixed layer in a one-dimensional test at a cost close to the standard scheme.

## Why it matters

Ocean and coupled model developers would use it on day one to set the mixing in the upper ocean. The depth of the warm layer affects the sea surface temperature and the heat exchanged with the air.

## The benchmark

Status: **needed**.

The reference is large-eddy simulations of the upper ocean over a range of winds, cooling rates and stratifications. A hidden set of cases, generated after the rule is frozen, is held back by the benchmark keepers. The harness reports the diffusivity error on the hidden cases, the mixed layer error in a one-dimensional test and the cost on one 64-core CPU node.

## What exists today

Standard vertical mixing schemes in ocean models use threshold rules based on the Richardson number, along with a background mixing. They are fast and widely used, but the thresholds are tuned and they produce abrupt changes. Learned rules have been tested offline, but few have been run in long coupled simulations.

## Where to start

Diagnose the diffusivity from large-eddy runs and plot it against the Richardson number and the surface forcing. Compare the thresholded scheme with the reference and find where it switches incorrectly. Fit a smooth function of the gradient Richardson number and the buoyancy forcing, and enforce a non-negative diffusivity. Test the rule in a one-dimensional model before a coupled run.

## What counts

Meets the target if all three lines pass on hidden cases. Partial credit for a rule that passes the diffusivity line offline, or one that gives a smooth mixed layer in a one-dimensional test but misses the depth line.
