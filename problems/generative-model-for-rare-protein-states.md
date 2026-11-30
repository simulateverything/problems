---
id: generative-model-for-rare-protein-states
title: A generative model that proposes rare protein states for sampling
short: A learned model that suggests shapes of a protein that simulations rarely visit, so that sampling can start from them and cover more of the landscape.
field: biology
tags:
- generative model
- rare states
- conformational ensemble
- sampling
- protein dynamics
difficulty: 86
benchmark: needed
status: open
reviewed: false
unlocks: Hidden states of a protein, such as transient pockets or intermediate shapes, could be proposed and checked without waiting for a rare event to occur by chance.
target:
- metric: Fraction of proposed rare states that a long reference simulation reaches within 2.5 Å RMSD, 15 held-out proteins
  goal: ≥ 0.4
- metric: Weighted coverage of the free energy landscape vs a long reference simulation, same proteins
  goal: ≥ 0.8 of the reference's low-energy states
- metric: Wall time to propose 10,000 states for one protein, one H100 GPU
  goal: ≤ 1 h
- metric: Licence
  goal: OSI-approved, weights and code public
compute: Training on large sets of simulation data costs thousands of GPU-days. Checking the proposals costs a few thousand GPU-hours per test protein.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: Runs the reference and the checks on the proposed states.
- name: MDAnalysis
  url: https://github.com/MDAnalysis/mdanalysis
  note: Analysis of trajectories for comparing the landscapes.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A protein's free energy landscape holds many states, but most simulations visit only the common ones. Rare states can matter for binding and function, and finding them by simulation can take a very long time. Generative models trained on structures can suggest new shapes, which may be a faster way to reach these states.

The difficulty is that a generated shape is not automatically a real one. The model may invent shapes that are physically impossible, and its suggestions must be checked by simulation. Weighting each state by its true probability is also hard.

The task is to build an open model that proposes rare protein states, and to show that the proposals are reached by long reference simulations on held-out proteins, with weights that reflect the landscape.

## Why it matters

Structural biologists and drug designers who want to know which hidden states a protein can adopt. They use it on day one to generate a set of candidate states to test with simulation or with experiment, rather than waiting for the states to appear by chance.

## The benchmark

Status: **needed**.

Use long reference simulations of held-out proteins as the ground truth for which states are reachable, and hold out proteins not used in training. Check each proposed state with a short restrained simulation, and count the ones that the reference reaches. Compare the weighted coverage of the landscape with the reference, and time the proposals on one H100.

## What exists today

Generative models of protein conformations can produce plausible ensembles, and some capture diverse states. Their weights are often unreliable, and rare states are the hardest to get right. Open models that are checked against long reference simulations on held-out proteins, with weights reported, are less common.

## Where to start

Start with a generative model for a single small protein and compare its ensemble with a long reference simulation. Add a check on each proposed state, using a short restrained run, and measure how many proposals are real. Then test on held-out proteins and report the weighting errors. Keep the model's training data separate from the reference runs.

## What counts

Meeting all targets earns full credit. Partial credit goes to a model that meets the reach target on held-out proteins, even if the landscape coverage target is missed.
