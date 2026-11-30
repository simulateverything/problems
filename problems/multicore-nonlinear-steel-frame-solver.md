---
id: multicore-nonlinear-steel-frame-solver
title: A multi-core solver for large nonlinear steel frames
short: A fast analysis tool for tall steel frame buildings that bend far enough for their own weight and sway to change how they carry load.
field: mechanics
tags:
- frames
- geometric-nonlinearity
- arc-length
- multicore
- steel
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: A structural engineer could check a whole tower for instability under many load cases in an afternoon, instead of picking a few cases to model by hand.
target:
- metric: Peak load of steel frame tests, predicted against the measured peak load in the published test reports
  goal: Within 5 %
- metric: Load-displacement path at five load steps, against a trusted reference code run on the same frames
  goal: Agreement within 1 % at each step
- metric: Wall time for a 3-D frame of 2 million unknowns with large displacements, one 64-core CPU node
  goal: ≤ 30 min
compute: One 64-core CPU node with 256 GB of memory. A run takes minutes to tens of minutes, and a load-case study needs hundreds. The work is in the solver and in making the arc-length method robust.
starting_points:
- name: OpenSees
  url: https://opensees.berkeley.edu
  note: A free structural analysis framework with nonlinear beam and frame elements, widely used in earthquake engineering.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A tall steel frame stands up by bending very little. Once it sways enough, its own weight pushes the sway further, and the frame can become unstable. Designers check this with second-order analysis, which tracks how the load and the deflection grow together. The check must cover many load combinations, so it is run many times.

The hard part is tracing the load path past the point where the frame stops taking more load. Plastic hinges form, members yield, and the stiffness drops. Standard solvers can stall or jump between branches at these points. Running this on many cores also takes care, because the matrices are sparse and the steps depend on each other.

The ask is a multi-core solver for second-order and inelastic analysis of steel frames. It should trace the full load path, find the peak load, and reproduce measured frame behavior within a few percent.

## Why it matters

Structural engineers designing tall or irregular steel buildings would use it on day one. They would run the full set of load cases, find which combinations govern, and check the stability margin before finalizing the frame.

## The benchmark

Status: **needed**.

Reference data come from published tests of steel frames and sub-frames, which report measured peak loads and load-deflection curves. The harness compares the predicted peak load and curve against these records. Fresh frame models are generated after the code is frozen and solved by a trusted reference code, and the load-displacement paths are compared at fixed load steps. Timing is measured on one 64-core CPU node.

## What exists today

OpenSees and several commercial codes can run second-order and inelastic frame analysis with well-known formulations. They reach the peak load for many frames, but long runs on large three-dimensional models can be slow, and tracing past the peak is not always smooth. The open gap is a multi-core solver that traces the full path on large models and is checked against measured frame tests, not only against other codes.

## Where to start

Start with a beam-column element that includes large displacements and plastic hinges, in a code you can read. Add an arc-length method with path switching at limit points. Parallelize the element loop and the sparse solve, and check that the answers do not change with the core count. Test first on single frames with published peak loads, then move to multi-story models. Record how often the solver needs manual steps, because that is the number users notice.

## What counts

Meeting the target needs the peak load line, the path agreement line and the timing line together. Partial credit goes to a verified second-order solver on single frames and to a multi-core run that matches the single-core answer on a multi-story model.
