---
id: ml-migration-barriers-interstitials
title: Machine-learned migration barriers for interstitial atoms
short: A learned model that predicts the energy barrier for small atoms, such as hydrogen or carbon, to move between interstitial sites in a metal.
field: materials
tags:
- interstitials
- migration-barriers
- machine-learning
- hydrogen
- diffusion
difficulty: 52
benchmark: needed
status: open
reviewed: false
unlocks: Barriers for small interstitial atoms in many metals could be estimated in seconds, so the effect of composition on their diffusion could be scanned.
target:
- metric: Mean absolute error in migration barrier against DFT nudged-elastic-band values for 500 blind hops of interstitials in bcc and fcc metals
  goal: ≤ 0.05 eV
- metric: Diffusion coefficient of hydrogen in one bcc metal at room temperature, against measured permeation or tracer values, within a factor
  goal: within a factor of 3
- metric: Time to predict barriers for 10⁴ hops, one H100 GPU
  goal: ≤ 10 min
compute: A few thousand DFT barrier calculations for training, each a few CPU-hours, plus GPU training. Predictions are fast.
starting_points:
- name: ASE
  url: https://wiki.fysik.dtu.dk/ase/
  note: Sets up the interstitial sites and nudged-elastic-band paths used for training.
- name: MACE
  url: https://github.com/ACEsuit/mace
  note: A machine-learned potential code whose energy model can be used to relax the barrier paths.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Small atoms such as hydrogen and carbon sit in gaps between the metal atoms, and they move through the metal by hopping between those gaps. Their barriers are sensitive to the local arrangement of metal atoms, and they decide how fast the atoms diffuse, which in turn controls embrittlement and storage. Each barrier needs a nudged elastic band calculation, which is slow when many environments must be covered.

This problem asks for a machine-learned model that predicts the migration barrier for an interstitial hop from the local arrangement of atoms, trained on DFT barriers for several bcc and fcc metals. It should reproduce barriers for blind hops, and give a hydrogen diffusion coefficient in one metal that matches measurements within a stated factor.

The difficulty is that barriers vary over a wide range, and the model must be accurate for the few hops that control transport.

## Why it matters

Materials engineers assessing hydrogen embrittlement or storage need diffusion rates for small atoms in many metals. On day one they would screen a list of alloys by predicted hydrogen diffusion, and choose which to test.

## The benchmark

Status: **needed**.

Reference barriers come from DFT nudged-elastic-band calculations with fixed settings, for interstitial hops in bcc and fcc metals. A blind set of 500 hops generated after the code is frozen is labelled by the benchmark keepers. Measured hydrogen permeation or tracer diffusion for one bcc metal is the external check. Reference hardware is one H100 GPU for predictions.

## What exists today

Nudged elastic band calculations for interstitial hops are common, and some studies fit simple models to them. Machine-learned barrier predictions have been reported for a few systems, but coverage across metals and tests on hidden hops are limited. Comparison with measured diffusion is usually qualitative.

## Where to start

Start with hydrogen in one bcc metal and compute the barriers for a set of hops in a few environments. Train a simple model on local geometry features, and check it on held-out hops. Extend to other metals and to carbon. Then compare the predicted diffusion of hydrogen with measurements, and record which hops dominate the predicted rate.

## What counts

A solution meets the target if the blind-set error and the hydrogen diffusion check hold within the time limit. Partial credit goes to a model that meets the barrier goal for one metal family, with the blind-set errors reported.
