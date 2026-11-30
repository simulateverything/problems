---
id: controller-design-plasma-emulator
title: Plasma response emulator for control design
short: A reduced model of how a tokamak plasma responds to coil currents, fast enough to design and test feedback controllers before they are used on a machine.
field: plasma
tags:
- control design
- emulator
- tokamak
- plasma response
- reduced model
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Control engineers could tune feedback gains on a model that behaves like the machine, and cut the number of costly test shots.
target:
- metric: Response of plasma position and shape to coil-current steps vs a full simulator, held-out scenarios
  goal: Within 10% of the reference response
- metric: Closed-loop stability margin of a controller tuned on the emulator vs on the full simulator
  goal: Within 20% of reference margin
- metric: Simulation speed, real time or faster, one laptop CPU
  goal: ≥ 10× real time
compute: Training data come from full plasma response simulations on a handful of scenarios, which takes a cluster for a week. The emulator then runs on a laptop.
starting_points:
- name: TORAX
  url: https://github.com/google-deepmind/torax
  note: Differentiable tokamak transport simulator, a fast base for testing reduced plasma models.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A tokamak keeps its plasma in place with feedback. Coils around the plasma push it back when it drifts, and a controller decides how hard to push. Designing that controller needs a model of how the plasma moves when the coil currents change.

Full plasma response simulators are accurate but slow, and they cannot run the many closed-loop tests that tuning needs. Test shots on a machine are costly, and an error in a live test can end a discharge.

This problem asks for a reduced model of the plasma response that runs much faster than real time, reproduces the response to coil currents across held-out scenarios, and lets a controller tuned on it keep its stability margin on the full simulator.

## Why it matters

Plasma control teams need to test gains before a shot. On day one, a team would run a set of candidate gains through the emulator and keep the three with the best margin for a test on the machine.

## The benchmark

Status: **needed**.

Reference data are responses from a full plasma response simulator on a public set of scenarios, plus the stability margins of controllers designed on that simulator. A held-out set of scenarios is generated with a fixed seed after the emulator is frozen, and each response is checked against the full simulator with the same coil inputs.

The harness reports response error, margin error and simulation speed on one laptop CPU.

## What exists today

Reduced plasma response models are used in control design at several tokamaks. They are tuned to particular devices and scenarios, and they are checked mostly on the cases they were built for. Honest status: the reduced models work for their own devices, but a general emulator with checked closed-loop margins across scenarios is not standard.

## Where to start

Build a set of scenarios with a full response simulator and fit a linear or low-order nonlinear model with a state-space form. Design a controller on the emulator, then test it on the full simulator for a set of held-out scenarios. Report the margin error and check how the error grows away from the training scenarios.

## What counts

An emulator that meets the response, margin and speed targets on held-out scenarios meets the goal. Partial credit goes to an emulator that meets the response target only, or that reproduces the margins for one scenario family.
