---
id: drop-sedimentation-solver
title: A fast, exact solver for falling rain and snow
short: A numerical routine that moves falling raindrops and snowflakes between model layers without losing or creating water.
field: climate
tags:
- sedimentation
- numerical methods
- precipitation
- conservation
- column model
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Cloud and climate models could drop precipitation through their layers without spurious drying or wetting.
target:
- metric: Water mass conservation over 10 simulated days in a one-dimensional column (relative error)
  goal: Exact to ≤ 10⁻¹⁰
- metric: Mass of rain reaching the ground, against a fine-step reference solution (relative error)
  goal: ≤ 0.1 %
- metric: Wall time for 100 layers over 10⁶ time steps, one 64-core CPU node
  goal: ≤ 1 min
compute: Weeks of work on a laptop. The reference solution is cheap to compute.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Raindrops and snowflakes fall through the air. Models must move this water from one layer to the next each time step. If the step is too large, the fall is too fast and water can pile up or disappear. This makes the amount of rain reaching the ground depend on the numerics.

Most models use simple upwind or first-order schemes for this step. They are stable, but they smear the fall and lose water when the fall speed changes quickly. Each model has its own tuned fix.

This problem asks for a sedimentation solver that conserves water, is accurate for a range of fall speeds and time steps, and is fast enough to run in every column of a model. It is a small problem, but it affects every rain and snow calculation.

## Why it matters

Model developers would use it on day one in any column physics code that moves precipitation between layers. An exact, cheap solver would remove a source of error that is currently hidden in tuning.

## The benchmark

Status: **needed**.

The reference is a fine-time-step solution of the same fall problem, computed once for each test profile with a range of fall speed profiles. Test profiles are generated after the solver is frozen, and the benchmark keepers hold back some of them. The harness reports the conservation error, the error in rain reaching the ground and the run time on one 64-core CPU node.

## What exists today

Most models use upwind or flux-limited schemes for sedimentation. These are simple and stable but diffuse the fall. Some models use sub-stepping with a fixed number of sub-steps, which costs time and can still lose water. Good solvers exist in the numerical literature, but their use in precipitation models is uneven.

## Where to start

Write the fall step as a flux balance across layers and check that the total water is conserved to machine precision. Compare an upwind scheme, a flux-limited scheme and a semi-Lagrangian scheme on one fall profile. Use the fall speed at the cell face, not at the cell centre. Test with fall speeds that change sharply with height.

## What counts

Meets the target if all three lines pass on the held-out profiles. Partial credit for a conservative solver that is accurate on the standard profiles but misses the time goal.
