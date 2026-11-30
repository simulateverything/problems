---
id: transfer-reactions-unstable-beams
title: Transfer reaction model for unstable-beam experiments
short: A reaction model that predicts how a nucleon is transferred onto or off a radioactive beam, to guide and read experiments.
field: nuclear
tags:
- transfer-reactions
- dwba
- radioactive-beams
- reaction-theory
- spectroscopic-factors
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Transfer experiments with rare isotopes could be read with a model that accounts for the reaction itself, which turns them into a way to measure single-particle structure.
target:
- metric: Angular distributions for (d,p) and (p,d) transfer on stable targets vs. measured data, reactions with projectile energies from 5 to 50 MeV per nucleon
  goal: Within stated uncertainty for ≥ 80% of points
- metric: Wall time for one transfer calculation with a full set of partial waves, one 64-core CPU node
  goal: ≤ 1 hour
- metric: 'Test: spectroscopic factors extracted for a set of stable reference reactions match published values'
  goal: ≤ 15% relative
compute: Many partial-wave and bound-state calculations for each reaction. Needs a CPU node, optical potentials, and measured angular distributions.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a transfer reaction, one nucleon is added to or removed from the target or the projectile. The angular distribution of the outgoing particles tells us the orbit the nucleon came from, and the size of the signal gives a spectroscopic factor. Such measurements are a main route to single-particle structure. Models of the reaction depend on optical potentials, on bound-state wavefunctions, and on the approximations used in the reaction theory. Those choices shift the extracted factors, and for unstable beams the inputs are less well known. The problem asks for a transfer model with clear, tested choices, that predicts angular distributions and extracts spectroscopic factors with stated errors.

## Why it matters

Experimental groups using rare-isotope beams would use the model to plan measurements and to extract structure from them. On day one, a user analyses a measured angular distribution and gets the spectroscopic factor with an error bar.

## The benchmark

Status: **needed**.

Reference values are measured (d,p) and (p,d) angular distributions on stable targets, with published spectroscopic factors for a set of reference reactions. The benchmark fixes the reactions and the optical potentials before the freeze. A held-out set of reactions, chosen by the benchmark keepers after the freeze, is used for the final score. The harness reports the fit quality, the extracted factors, and the run time on one 64-core CPU node.

## What exists today

Distorted-wave Born approximation codes are standard and widely used for transfer reactions on stable targets. They give good angular distributions for many cases, and the extracted factors carry model-dependent errors of several tens of percent in some cases. Coupled-channels treatments exist but are costly. For unstable beams, the optical potentials are poorly known, and the model choices are not tested in a common way.

## Where to start

Take a well-studied stable (d,p) reaction with published data, and reproduce its angular distribution with a standard distorted-wave code. Vary the optical potentials within their known spread, and see how the extracted factor changes. Build a test that compares the factors with published values for several reactions. Then add an option for the unstable-beam inputs, and check its sensitivity. Document every choice.

## What counts

The target is met when at least 80% of held-out angular points agree with the measurements within stated uncertainty, the reference spectroscopic factors match within 15%, and a run fits the time limit. Partial credit goes to correct angular distributions for one stable reaction, with the factor test documented.
