---
id: turbulent-droplet-collision-kernel
title: Droplet collision rates in turbulent air
short: A formula that predicts how often cloud droplets bump together inside turbulent air, which speeds up rain formation.
field: climate
tags:
- turbulence
- collision kernel
- droplets
- rain formation
- closure
difficulty: 46
benchmark: needed
status: open
reviewed: false
unlocks: Cloud schemes could include the effect of turbulence on rain formation without running a full turbulence simulation.
target:
- metric: Collision kernel against direct numerical simulation across turbulence strengths and droplet sizes (relative error)
  goal: ≤ 10 %
- metric: Held-out turbulence levels and droplet size pairs not used for fitting (relative error)
  goal: ≤ 20 %
- metric: Cost per kernel evaluation, one 64-core CPU node
  goal: ≤ 10 μs
compute: A few GPU-weeks to generate the direct simulation reference. The closure itself runs on a CPU.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Two droplets collide when they come close enough and their paths cross. In still air, droplets of different sizes fall at different speeds and collide that way. In turbulent air, eddies stir the droplets together, and they collide much more often. Turbulence can speed up rain formation a lot.

Climate and cloud models usually leave turbulence out of the collision rate, or they use a rough correction. Direct simulations of small droplets in turbulence capture the effect but are too costly to run in a model. The answer is a rate that depends on the turbulence strength and the droplet sizes.

This problem asks for a closure that predicts the collision kernel from a few turbulence and droplet properties. It should match direct simulations across a range of conditions and run in a fraction of a microsecond on a CPU.

## Why it matters

Cloud microphysics teams would use it on day one to add turbulence to bin and bulk schemes. It would show when turbulence matters for rain, which is useful for both models and field interpretation.

## The benchmark

Status: **needed**.

The reference is direct numerical simulations of droplets in turbulent flow, run over a grid of turbulence strengths and droplet size pairs. The team holds back some turbulence levels and size pairs, generated after the closure is frozen. The harness reports the kernel error on the training grid and on the held-out set, and it times evaluations on one 64-core CPU node.

## What exists today

Several closures exist for the turbulent collision kernel and are used in research cloud models. They capture the main trends in turbulence strength and droplet size. They are less accurate for large droplets and for strong turbulence, and their ranges of validity are often narrow. Direct simulations remain the reference.

## Where to start

Tabulate the direct simulation results over the turbulence and size grid. Start with an existing closure and measure where it fails. Fit a correction in terms of a few dimensionless numbers, such as the Stokes number and the energy dissipation rate. Keep the closure smooth so that it can be used in a numerical model without oscillations.

## What counts

Meets the target if all three lines pass on held-out cases. Partial credit for a closure that beats existing closures on the training grid, or one that is accurate across a narrower range of turbulence.
