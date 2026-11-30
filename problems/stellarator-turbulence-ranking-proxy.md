---
id: stellarator-turbulence-ranking-proxy
title: Cheap turbulence proxy that ranks stellarator designs
short: A fast model that predicts turbulent heat loss in a stellarator, good enough to rank candidate designs in the same order as full simulations.
field: plasma
tags:
- turbulence
- stellarator
- gyrokinetics
- surrogate
- design ranking
difficulty: 80
benchmark: needed
status: open
reviewed: false
unlocks: Stellarator designs could be compared on turbulent heat loss across thousands of candidate shapes, not just the handful that full simulations can cover.
target:
- metric: Rank correlation of predicted heat flux vs a nonlinear gyrokinetic reference, held-out designs
  goal: Spearman ≥ 0.9
- metric: Median ratio of predicted to reference heat flux, held-out designs
  goal: Within 30%
- metric: Wall time per design, one H100 GPU
  goal: ≤ 1 min
compute: Generating reference cases needs large GPU allocations, tens of thousands of GPU-hours for a useful set. The proxy itself is quick once trained.
starting_points:
- name: GX
  url: https://bitbucket.org/gyrokinetics/gx
  note: GPU-native gyrokinetic code that makes new reference cases cheaper to generate.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Turbulence inside a stellarator carries heat out of the plasma, and the size of that loss depends on the detailed shape of the field. Nonlinear gyrokinetic simulations predict it well, but each case is very expensive. Designers want to compare hundreds of stellarator shapes, and full simulations cover only a few.

A cheaper proxy is attractive, but it has to rank designs correctly. Getting the absolute level right within a factor is less important than getting the order right, because the order is what picks the best shape. Many simple proxies fail on this, especially for shapes far from the ones they were built for.

This problem asks for a proxy for turbulent heat loss in a stellarator. It must rank held-out designs in the same order as full nonlinear simulations, with an absolute level that is roughly right, and it must run in about a minute per design.

## Why it matters

Stellarator design teams need a turbulence estimate inside the design loop, not after it. On day one, a team would score a few thousand candidate shapes with the proxy, and send the top fifty to full simulation.

## The benchmark

Status: **needed**.

Reference data are nonlinear gyrokinetic heat fluxes on a public set of stellarator configurations. A held-out set of designs is generated with a fixed seed after the proxy is frozen, and each is checked against a full nonlinear run with the same inputs. The test set includes designs far from the training range.

The harness reports rank correlation, level error and wall time on one H100 GPU.

## What exists today

Full nonlinear gyrokinetic codes for stellarators give reliable heat fluxes, but each case takes large computing resources. Quasilinear and reduced models exist for stellarators, and they are fast, but their ranking of designs is less reliable outside the range they were tuned on. Honest status: the reference is trusted, the fast models are rough, and no proxy is yet shown to rank designs well across a wide shape family.

## Where to start

Generate a training set of reference fluxes on a spread of stellarator shapes, using a GPU gyrokinetic code. Build features from the linear instability and geometry, and train a model that predicts the flux. Use active learning to choose which shapes to simulate next. Test ranking on held-out shapes, not just level error, and report where the ranking breaks down.

## What counts

A proxy that meets the rank-correlation target and the level target on held-out designs, in under a minute on one H100 GPU, meets the goal. Partial credit goes to a proxy that meets the rank target on the public set but not on the held-out designs.
