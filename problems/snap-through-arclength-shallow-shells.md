---
id: snap-through-arclength-shallow-shells
title: Robust path tracing through snap-through of shallow shells
short: A solver method that follows the full load path of a shallow dome or arch as it suddenly snaps into a new shape, including the parts where the load falls.
field: mechanics
tags:
- snap-through
- arc-length
- nonlinear
- shells
- path-following
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Designers of thin domes, canopies and deployable structures could see the whole load path, including the snap, and set a margin against the real collapse load.
target:
- metric: Limit point and snap-back loads for a shallow spherical cap under point load, against the published reference curve
  goal: Within 1 %
- metric: Share of 200 shallow shell cases where the full equilibrium path is traced without manual intervention
  goal: ≥ 95 %
- metric: Wall time per case, one 16-core CPU node
  goal: ≤ 5 min
compute: One 16-core CPU node. Each case takes minutes, and the test set needs a few hours. The difficulty is in the continuation method, not in the mesh size.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A shallow dome or arch can hold its shape under a small load, then suddenly snap into a new shape when the load passes a limit. Beyond that point the load may fall as the displacement keeps growing, and the structure can snap back. This is called snap-through, and it decides how much load a shallow shell can carry.

Tracing this path with a standard solver is hard. Near the limit point the stiffness matrix becomes nearly singular, and a simple load-controlled method stalls. Arc-length methods can pass these points, but they can also jump onto the wrong branch or step over a second limit point. Small changes in the step size can change which branch is followed.

The ask is a path-following method for shallow shells that traces the full equilibrium path, including snap-back, and finds the limit loads accurately across a wide range of shell shapes.

## Why it matters

Designers of thin domes, membrane roofs and deployable structures would use it on day one. They would trace the load path for each candidate shape, see where the snap occurs, and set a design load below it.

## The benchmark

Status: **needed**.

Reference curves come from published analyses of shallow spherical caps under point load, which give limit and snap-back loads for known rise-to-thickness ratios. The held-out set is 200 shallow shell cases generated after the code is frozen, each with a reference path from a trusted reference code. The harness reports the load error at the limit points, the share of cases traced without manual steps, and the time per case on one reference node.

## What exists today

Arc-length and path-switching methods are standard in nonlinear finite element codes, and many trace simple snap-through well. They can still fail on shells with several close limit points, and they often need manual step control. The gap is a documented method that traces complete paths reliably across a large set of shells and reports when it cannot.

## Where to start

Begin with the classic shallow spherical cap problem and a simple arc-length method in a small code. Compare the limit load with the published curve. Add branch switching at bifurcation points, and a step-size control that reduces the step near limit points. Test on shells with two or three limit points. Log every case where the method stops, so the failure modes are clear.

## What counts

Meeting the target needs the limit load line, the tracing share and the timing line together. Partial credit goes to a method that matches the published limit loads for one cap family, and to one that traces the full path for at least 80 % of a set of 50 cases.
