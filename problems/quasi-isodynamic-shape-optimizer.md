---
id: quasi-isodynamic-shape-optimizer
title: Quasi-isodynamic plasma shapes that hold fast particles
short: An optimizer that searches stellarator shapes whose magnetic field keeps energetic particles inside, using fast confinement checks.
field: plasma
tags:
- stellarator
- quasi-isodynamic
- shape optimization
- confinement
- fusion
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Designers could explore a wide family of confined-particle stellarator shapes in a week, and drop shapes that lose heat early.
target:
- metric: Neoclassical energy flux at fixed test surfaces, vs a high-accuracy drift-kinetic reference, on a held-out shape set
  goal: Within 10% of reference
- metric: Fraction of published quasi-isodynamic benchmark shapes reproduced to the same field-error class, pass/fail
  goal: All benchmark shapes reproduced
- metric: Wall time to optimize one shape from a published start, one 64-core CPU node
  goal: ≤ 24 hours
compute: Each design loop calls an equilibrium and a confinement check many times. A single shape takes one CPU node a day, and a search over many shapes needs a cluster or GPUs.
starting_points:
- name: DESC
  url: https://github.com/PlasmaControl/DESC
  note: Differentiable 3D equilibrium code, so shape gradients are available inside an optimizer.
- name: SIMSOPT
  url: https://github.com/hiddenSymmetries/simsopt
  note: Optimization framework with stellarator-specific objectives already in place.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A quasi-isodynamic stellarator is a twisted magnetic cage shaped so that particles bouncing along the field stay confined. The shape decides how well the cage holds energetic particles and how much heat leaks out. Finding a good shape means searching a very large space of possible surfaces.

Every candidate needs two things: an equilibrium of the plasma, and a measure of how fast particles are lost. The most faithful loss measure comes from drift-kinetic solvers, and these are slow. Shape searches therefore use cheap proxies, which can rank shapes wrongly when the field changes sharply.

This problem asks for an optimizer that searches quasi-isodynamic shapes using a confinement measure fast enough for a design loop, and accurate enough that the best shape it finds is also the best one under a high-accuracy check.

## Why it matters

Design teams working on quasi-isodynamic stellarators would use the tool to pick a shape family before committing to coils. On day one they would run it on a set of candidate boundaries and keep the top five for detailed review.

## The benchmark

Status: **needed**.

Reference data are drift-kinetic results on a set of published stellarator shapes, plus a benchmark of quasi-isodynamic shapes with known confinement. A separate set of shapes is generated with a fixed random seed after the code is frozen, so the tool cannot have been tuned on it. Each held-out shape is checked against a high-accuracy drift-kinetic code.

The harness reports neoclassical flux error and wall time on one 64-core CPU node.

## What exists today

SIMSOPT and DESC can optimize shapes with differentiable objectives, and drift-kinetic codes give accurate confinement values. The gap is the link between them: accurate confinement checks are too slow to sit inside an optimizer, and cheap proxies can misrank shapes. Most published quasi-isodynamic shapes were found with proxies and then checked by hand. Honest status: good shapes can be found, but the search is slow and the proxy can mislead.

## Where to start

Begin with a differentiable equilibrium code and a cheap confinement proxy, then measure how often the proxy ranks shapes in the same order as a drift-kinetic reference. Add the expensive check only to the top candidates, a multi-fidelity approach. Use gradient-based search for local refinement and a global method for choosing starting shapes. Save every candidate and its checks so the benchmark can audit the search.

## What counts

A tool that reaches the flux accuracy, reproduces all benchmark shapes and fits the wall-time limit meets the goal. Partial credit goes to tools that reproduce the benchmark shapes with a slower method, or that match the flux accuracy on the held-out set but run over the time limit.
