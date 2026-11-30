---
id: irc-tracing-robust-step-control
title: Robust reaction-path tracing from a transition state
short: A method that follows the path downhill from a transition state to the reactant and product reliably, even where the path curves sharply.
field: chemistry
tags:
- intrinsic reaction coordinate
- reaction paths
- transition states
- numerical methods
- step control
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Every barrier calculation would come with a confirmed reactant and product, so mislabelled reactions and skipped paths would be caught automatically.
target:
- metric: Fraction of held-out transition states for which the traced path ends at the correct reactant and product, versus high-level reference paths
  goal: ≥ 98% of cases
- metric: Mean energy difference between the traced path and the reference path at the same arc length, held-out set
  goal: ≤ 0.2 kcal/mol
- metric: Number of quantum energy and gradient calls per traced path, one 8-core CPU node
  goal: ≤ 300 calls
compute: A few CPU-weeks to implement and test the step control. Each test path needs a few hundred quantum calls.
starting_points:
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library with path and optimization tools that the step control can extend.
- name: Psi4
  url: https://github.com/psi4/psi4
  note: Open quantum code that can supply the gradients for the reference paths.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Once a transition state is found, the intrinsic reaction coordinate traces the path downhill to the reactant and the product. This check confirms that the saddle point really connects the species the chemist expects. The tracing is fragile: a step that is too large jumps across a bend, and a step that is too small wastes many calculations.

The problem is to build a step control for path tracing that reliably follows the correct route on held-out reactions, including reactions with sharp curvature and flat regions, and that reaches the right reactant and product in a modest number of quantum calls. The method must also detect paths that do not reach the expected minima.

Reliable tracing would make the reaction map behind each barrier trustworthy.

## Why it matters

Mechanism studies depend on knowing where a barrier leads. On day one, a team could check a set of barriers for a reaction family and see which transition states connect the reactants they expect and which do not.

## The benchmark

Status: **needed**.

Reference paths come from high-quality tracing with small steps on a set of reactions, generated before the control is frozen. A held-out set of transition states is chosen once by the benchmark keepers and not used in tuning. The harness reports the end-point correctness and the energy difference along the path on that set, and counts quantum calls on one 8-core node.

## What exists today

Standard path tracing methods are implemented in many codes, and they work well for smooth paths. They can fail on sharp bends, shallow regions and multi-step pathways, where the end point is wrong or the step count explodes. Adaptive step sizes help, but failure detection is often weak.

## Where to start

Compare a standard tracing method with very small steps on a set of reactions to build reference paths. Add an adaptive step control based on the change in gradient direction, and test end-point correctness. Add a check that flags paths whose end points do not match the expected minima, and test on held-out transition states.

## What counts

A submission meets the target if at least 98% of held-out paths end at the correct species, energy differences are at or below 0.2 kcal/mol, and each path uses at most 300 quantum calls on one 8-core node. Partial credit goes to a control that works for smooth paths and to a failure flag that catches most of the wrong end points.
