---
id: toroidal-momentum-transport-gyrokinetic-model
title: Fast model of toroidal momentum transport from turbulence
short: A quick model of how turbulence spins the plasma up or slows it down, which sets the rotation that helps hold a fusion plasma together.
field: plasma
tags:
- gyrokinetics
- momentum transport
- plasma rotation
- tokamak
- reduced model
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Rotation profiles could be predicted in design studies that need them, rather than assumed or fitted to past machines.
target:
- metric: Toroidal momentum flux vs nonlinear GENE on held-out tokamak cases, relative error
  goal: ≤ 25 %
- metric: Sign of the momentum flux (inward or outward pinch) vs nonlinear GENE, held-out cases, fraction correct
  goal: ≥ 90 %
- metric: Time per radial location, one 64-core CPU node
  goal: ≤ 1 s
compute: Linear and nonlinear gyrokinetic runs on a CPU or GPU cluster to build the reference set. The model itself runs on a CPU node.
starting_points:
- name: GENE
  url: https://genecode.org
  note: Provides nonlinear momentum flux references for tokamak cases.
- name: GX
  url: https://bitbucket.org/gyrokinetics/gx
  note: GPU-native gyrokinetic code that can generate new momentum flux cases.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A fusion plasma can rotate, and rotation helps keep turbulence in check. The rotation is set by how turbulence moves momentum across the plasma. That transport can push the plasma inward or outward, and its direction is not obvious from the plasma settings alone.

Gyrokinetic codes can compute the momentum flux, but only with the same cost as the heat flux. Reduced models exist, yet they are often fitted to a few experiments and may get the sign wrong in regions the fit did not cover.

The problem asks for a fast model of the toroidal momentum flux that matches nonlinear gyrokinetic results, including the direction of the flux, on cases it was not built from.

## Why it matters

Tokamak and stellarator design studies need rotation profiles to predict stability and confinement. On day one, a team could estimate the rotation profile for a candidate design and see whether it is strong enough to matter.

## The benchmark

Status: **needed**.

The reference is a set of nonlinear GENE momentum flux results for tokamak cases across a range of gradients, shear and collisionality. A held-out set of cases is generated after the model is frozen, and only those cases are used for the final score. The harness reports the relative error and the sign agreement on the held-out set, and times one radial point on one 64-core CPU node.

## What exists today

Reduced quasilinear models for momentum transport are in use in some transport codes and are fast. Their accuracy is strongest in the parameter ranges they were fitted to. Fully nonlinear momentum flux calculations are accurate but expensive, and checked comparisons across codes for momentum transport are fewer than for heat transport.

## Where to start

Start with a small set of nonlinear momentum flux cases and see how the flux changes with the temperature gradient and the shear. Build a model on the linear mode structure, since the sign of the flux is linked to it. Test the sign first, because a wrong sign is the most damaging error. Check the model against cases with very different collisionality. Report which cases it gets wrong, and why.

## What counts

A model that meets the flux error, sign and timing targets on the held-out cases meets the problem. Partial credit goes to a model that gets the sign right on held-out cases but not the magnitude, or one that is accurate on tokamak cases but not on stellarator-like cases.
