---
id: symplectic-timestep-error-control
title: Error-controlled time-stepping for cosmological N-body
short: A rule that picks how big each simulation step can be, so the orbits of particles stay accurate without wasting time on steps that are too small.
field: cosmology
tags:
- time-integration
- n-body
- symplectic
- error-control
- cosmology
difficulty: 29
benchmark: needed
status: open
reviewed: false
unlocks: Simulations would take fewer steps for the same accuracy, and users would know the error they accept at each step.
target:
- metric: Relative position error of particles after a fixed run, vs a reference run with 10× smaller global steps
  goal: ≤ 0.5% at z = 0
- metric: Number of force evaluations for a 512³-particle box, one 64-core CPU node
  goal: ≤ 70% of a fixed-step baseline at the same accuracy
- metric: Power spectrum error at k below 1 h/Mpc vs the reference run, measured on one 64-core CPU node
  goal: ≤ 0.2%
compute: A few CPU nodes for a set of medium boxes. Reference runs with small steps are the main cost.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An N-body code moves each particle in small steps through time. The step size sets how well the code follows the orbit of a particle, and how fast the simulation runs. A fixed step that is safe in dense regions wastes time in empty regions, while a fixed step that is large enough for empty regions breaks in dense ones.

Most codes use a symplectic integrator, which keeps energy from drifting over long runs. Choosing the step length is harder. Common rules look at the local acceleration, but they are often tuned by hand and their errors are not measured against a standard.

The ask: a step-size rule with an explicit error estimate, tested on cosmological boxes, that reaches a set accuracy with fewer force evaluations than a fixed step.

## Why it matters

Teams that generate many simulations for a survey need a fixed accuracy at the lowest cost. On day one, a group would use this rule to set up a large suite of boxes and know the error budget of each one.

## The benchmark

Status: **needed**.

Reference runs use very small global steps on the same initial conditions, which are generated with fixed seeds. Test boxes are drawn from a set of seeds chosen after the rule is frozen. The harness reports the position error at z = 0, the number of force evaluations, and the power spectrum error on one 64-core CPU node.

## What exists today

Most N-body codes use block or hierarchical time-stepping, with particles grouped into time bins by local acceleration. These schemes work well in practice and are used in many production runs. The error they introduce is usually checked by convergence tests on a few boxes rather than by a general bound. Few codes give users a simple error estimate that holds across a wide range of cosmologies.

## Where to start

Begin by building the reference runs, and measure how position error grows with the global step. Compare the usual acceleration-based rule with one based on a local error estimate. Test the rules on boxes with strong clustering, since the errors there are largest. Check that the chosen rule keeps energy drift small over the full run length, and record the number of force evaluations at each accuracy level.

## What counts

A solution meets the target when it reaches the position and power spectrum error lines with at most 70% of the force evaluations of a fixed-step baseline. Partial credit goes to a rule that meets the position error line, or one that gives a usable error estimate without a speed gain.
