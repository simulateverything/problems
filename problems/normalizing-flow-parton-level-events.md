---
id: normalizing-flow-parton-level-events
title: Normalizing-flow generator for parton-level QCD dijet events
short: A trained flow that produces parton-level dijet events directly, skipping the slow phase-space sampling of the standard generator.
field: particle
tags:
- normalizing-flows
- event-generation
- parton-level
- qcd
- generative-models
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Parton-level samples for jet studies could be produced in seconds per million events, which frees compute for the detector and shower steps.
target:
- metric: Distributions of dijet invariant mass and rapidity difference against a reference generator sample at the same settings, χ² per bin over 30 bins, 10⁶ events
  goal: ≤ 1.1× reference
- metric: Unweighting efficiency of the generated events against the target density, one H100 GPU
  goal: ≥ 50%
- metric: Wall time to generate 10⁶ parton-level events, one H100 GPU
  goal: ≤ 30 s
compute: Training on a few million reference events, then sampling on a GPU. Training takes a few hours on one GPU.
starting_points:
- name: MadGraph5_aMC@NLO
  url: https://launchpad.net/mg5amcnlo
  note: Generator that produces the reference parton-level events for training and tests.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Parton-level events are the first output of a collider simulation. They give the momenta of the outgoing quarks and gluons for a given process. Standard generators build these events by sampling phase space with adaptive grids and weighting each point by the matrix element. For a few final-state particles this is fast, but for jet studies with many events it is a large cost, and the adaptive grids must be rebuilt for each new setting.

Normalizing flows learn an invertible map from a simple distribution to the phase-space density, and they give exact densities that can be used for unweighting. The difficulty is in learning sharp peaks, such as the t-channel poles of QCD, and in keeping the efficiency high across the range of invariant masses.

The ask is a flow that generates unweighted parton-level dijet events with a stated efficiency, and whose distributions match a reference generator within the stated χ².

## Why it matters

Jet studies, such as calibration of jet energy scales and tests of jet substructure, start from parton-level samples. Faster generation lets analysts run more variations of the settings and keep their statistics high at large dijet masses.

## The benchmark

Status: **needed**.

The reference is a parton-level sample from an established generator, with the same process, scales and parton distribution set. The held-out part is a set of settings, such as a different collision energy or a minimum transverse momentum cut, not used in training, with reference events generated after the flow is frozen. The harness compares the distributions, measures the unweighting efficiency and times generation on one H100 GPU.

## What exists today

Flow-based and other generative approaches have been studied for phase-space sampling of simple processes and for some multi-jet processes, with good results on the learned peaks. Standard adaptive generators remain the default, because they are validated and handle arbitrary processes. A general, validated flow for dijet events across settings is not yet in common use.

## Where to start

Train a flow on 2 → 2 QCD events from a reference generator with a fixed minimum transverse momentum, and compare the dijet mass distribution. Measure the unweighting efficiency, and add the peaks in the rapidity difference to the training. Test a new minimum transverse momentum, and then a new collision energy as the held-out case.

## What counts

The flow meets the target if its distributions match the held-out reference and the unweighting efficiency and timing are met. Partial credit goes to a flow that matches the reference for one 2 → 2 setting, and to a measured unweighting efficiency on that setting.
