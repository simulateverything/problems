---
id: rotating-tokamak-equilibrium-solver
title: Tokamak equilibrium solver with plasma rotation and flows
short: A solver for the shape of a rotating fusion plasma, where the flow of the plasma changes the magnetic balance that holds it together.
field: plasma
tags:
- equilibrium
- rotation
- flows
- tokamak
- mhd
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Designs and experiment analyses could include rotation effects in the equilibrium, not only as a correction afterwards.
target:
- metric: Flux surface shape and pressure profile vs a reference rotating equilibrium code, benchmark cases, relative difference
  goal: ≤ 2 %
- metric: Shift of the magnetic axis vs reference, benchmark cases, mean difference
  goal: ≤ 1 % of the minor radius
- metric: Wall time for one rotating equilibrium solve, one 64-core CPU node
  goal: ≤ 1 min
compute: A CPU node for development and timing. Reference solutions from a rotating equilibrium code are cheap per case.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Plasma in a tokamak often rotates fast. The rotation pushes the plasma outward, shifts the magnetic axis and changes the pressure balance. Standard equilibrium solvers assume no rotation, so their results are corrected by hand when rotation matters, and the corrections can be inaccurate for strong rotation.

A rotating equilibrium is a harder problem. The pressure and the flow both change the magnetic surfaces, and the flow must be prescribed or solved for as part of the equilibrium. The equations are coupled, and the iteration can be slow to converge when the rotation is strong.

The problem asks for a rotating equilibrium solver that matches a reference code on benchmark cases with strong rotation, and that converges reliably on a CPU in minutes.

## Why it matters

Experiment analysts and designers need equilibria that include rotation, because it shifts the edge and the stability limits. On day one, a team could reconstruct a rotating discharge without a hand correction.

## The benchmark

Status: **needed**.

The reference is a set of rotating equilibria from an established code, for benchmark tokamak cases with a range of rotation speeds. A held-out set of cases with new speeds and shapes is generated after the solver is frozen. The harness compares flux surfaces, pressures and axis shifts on that set, and times one solve on one 64-core node.

## What exists today

Rotating equilibrium solvers exist in several codes and are used in analysis. They are well checked for moderate rotation. For strong rotation near the edge, the convergence is less reliable, and the results depend on the flow model used. Comparisons across codes are limited to a few cases.

## Where to start

Start with a non-rotating benchmark and reproduce its equilibrium. Then add rotation with a simple flow profile, and compare the axis shift with the reference. Use a damped iteration and check convergence at each step. Test strong rotation last. Report the rotation speeds at which the solver stops converging, and the flow models it works with.

## What counts

A solver that meets the flux, axis-shift and timing targets on the held-out cases meets the problem. Partial credit goes to a correct solver at moderate rotation only, or one that matches the axis shift but not the flux surfaces.
