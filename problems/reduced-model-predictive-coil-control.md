---
id: reduced-model-predictive-coil-control
title: Reduced model for predictive coil control of plasma shape
short: A reduced model that lets a controller plan coil currents ahead of time to keep a tokamak plasma in shape, in real time.
field: plasma
tags:
- model predictive control
- reduced order model
- tokamak
- shape control
- real-time
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Shape controllers could plan several steps ahead and avoid limits, instead of only correcting errors as they appear.
target:
- metric: Predicted plasma shape over a 50 ms horizon vs a full simulator, held-out scenarios
  goal: Within 2 cm at the boundary
- metric: Constraint violations in closed-loop runs vs the full simulator, held-out scenarios
  goal: No more than the full-simulator controller
- metric: Solve time per control step, one laptop CPU core
  goal: ≤ 1 ms
compute: Training uses full simulator runs on a set of scenarios, which takes a cluster for days. The controller itself runs on one CPU core.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A tokamak shape controller adjusts coil currents many times a second to keep the plasma in place. Most controllers react to errors after they appear. Predictive control instead plans a series of coil moves that keep the shape inside its limits over the next few steps.

Predictive control needs a model of how the shape responds to the coils, and it must solve an optimization at every step. A full simulator is too slow for that, and a crude model can plan moves that break the limits in practice.

This problem asks for a reduced model of plasma shape response that is accurate over a short horizon and fast enough for a predictive controller. It must keep the closed loop within limits as well as the full-simulator controller does.

## Why it matters

Shape control teams need controllers that avoid limits during fast transients. On day one, a team would replay a planned scenario with the reduced model in the loop and check that the predicted shape stays inside the wall clearance.

## The benchmark

Status: **needed**.

Reference data are plasma shape responses from a full simulator on a public set of scenarios with coil-current inputs. A held-out set of scenarios is generated with a fixed seed after the model is frozen, and each closed-loop run is compared with the full-simulator controller on the same inputs. Constraint limits are fixed in the benchmark spec.

The harness reports shape error, constraint violations and solve time on one laptop CPU core.

## What exists today

Reduced shape response models and linear predictive controllers are used on several tokamaks. They work well near their design point and can lose accuracy during fast moves. Honest status: linear models are reliable for small moves, and nonlinear predictive control is still largely a research topic on real machines.

## Where to start

Generate shape responses from a full simulator on a few scenarios and fit a low-order model in a state-space form. Set up a predictive controller with the shape limits as constraints, and test in closed loop against the full simulator on held-out scenarios. Start with a linear model and add nonlinear terms only where the error demands it.

## What counts

A reduced model and controller that meet the shape, violation and solve-time targets on held-out scenarios meet the goal. Partial credit goes to a controller that meets the shape target but not the violation target.
