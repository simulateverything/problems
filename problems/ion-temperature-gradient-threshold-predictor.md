---
id: ion-temperature-gradient-threshold-predictor
title: Fast prediction of the turbulence threshold in shaped plasmas
short: A quick rule that tells whether a fusion plasma's temperature gradient is steep enough to start turbulent heat loss, for any magnetic shape.
field: plasma
tags:
- gyrokinetics
- threshold
- linear stability
- tokamak
- stellarator
difficulty: 34
benchmark: needed
status: open
reviewed: false
unlocks: Designers could check whether a candidate plasma sits above or below the turbulence threshold in seconds, before any full simulation.
target:
- metric: Critical temperature-gradient threshold vs the value where nonlinear GENE runs first show sustained heat flux, Cyclone-type and shaped cases
  goal: Within 10 %
- metric: Classification of stable or unstable cases vs nonlinear GENE, on held-out shaped geometries, fraction correct
  goal: ≥ 95 %
- metric: Time per geometry and parameter point, one 64-core CPU node
  goal: ≤ 1 s
compute: Linear gyrokinetic eigenvalue runs on a CPU node for training and checking, plus a few nonlinear reference runs near threshold on a cluster.
starting_points:
- name: GENE
  url: https://genecode.org
  note: Provides linear and nonlinear gyrokinetic reference results near threshold.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A plasma turbulence threshold is the steepness of the temperature profile at which small swirls start to carry heat out. Below it, the plasma is calm and holds heat well. Above it, heat leaks quickly. Designers want to know where this line lies for a given magnetic shape, because it sets how hot the core can be kept.

The threshold is found today by running linear and nonlinear gyrokinetic codes at many points. Linear runs are cheap, but the link between a linear growth rate and the real onset of nonlinear heat loss is not simple. Simple rules often miss it in shaped geometries.

The problem asks for a rule or small model that predicts the threshold across a range of shapes and checks it against nonlinear runs, not just linear ones.

## Why it matters

Fusion design groups use the threshold to choose temperature and shape targets early in a design study. On day one, a designer could sweep many candidate shapes and drop the ones that sit far above the threshold before running expensive codes.

## The benchmark

Status: **needed**.

Reference points are nonlinear GENE runs at the temperature gradient where sustained heat flux first appears, for the Cyclone-type case and for a set of shaped geometries. The shaped geometries used for testing are generated after the rule is frozen, so the rule cannot be tuned on them.

The harness reports the threshold error and the classification accuracy on the held-out cases, and times the rule on one 64-core CPU node.

## What exists today

Simple critical-gradient formulas and the linear growth rate are widely used. They work well for circular tokamak cross-sections but are less reliable for strongly shaped or stellarator-like geometries, where nonlinear onset can differ from the linear prediction. Full nonlinear scans give the right answer but cost far more per point. There is no widely accepted, validated rule that covers all shapes.

## Where to start

Start with the Cyclone base case and fit a threshold rule to linear growth rates, then compare with the first nonlinear onset. Add shaped geometries one family at a time and track where the rule breaks. Try including the linear mode structure, not only the growth rate, because that carries information about the saturation. Run a few nonlinear checks near every predicted threshold, since errors are largest there. Document the geometries where the rule fails.

## What counts

A rule that meets the threshold accuracy and classification targets on held-out shaped cases meets the problem. Partial credit goes to a rule that is accurate on circular tokamak cases only, or one that matches linear thresholds but has not been checked against nonlinear runs.
