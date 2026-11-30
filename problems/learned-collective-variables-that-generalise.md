---
id: learned-collective-variables-that-generalise
title: Learned collective variables that work on proteins they were not trained on
short: A learned way to describe a protein's shape change with a few numbers, so that enhanced sampling can push the right motion on new proteins.
field: biology
tags:
- collective variables
- machine learning
- enhanced sampling
- generalisation
- protein dynamics
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Enhanced sampling could be set up for a new protein without hand-picking the distances that describe its motion, which is often where projects stall.
target:
- metric: Fraction of held-out proteins where the learned variable separates the two end states with a free energy barrier within 1.5 kcal/mol of the reference, 25 held-out proteins
  goal: ≥ 0.6
- metric: Recovery of the slow motion's timescale, Markov model of unbiased simulations, same proteins
  goal: within a factor of 2 for ≥ 70% of proteins
- metric: Cost to learn the variable for a new protein, one H100 GPU, excluding the trained model
  goal: ≤ 6 h
- metric: Licence
  goal: OSI-approved, weights and code public
compute: Training on unbiased simulations of training proteins costs thousands of GPU-days. A new protein needs hours of GPU time after that.
starting_points:
- name: PLUMED
  url: https://www.plumed.org
  note: The standard enhanced sampling library, where learned variables would be used.
- name: PyEMMA
  url: https://github.com/markovmodel/PyEMMA
  note: Markov model tools for checking the timescales of the slow motion.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Enhanced sampling needs a few numbers, called collective variables, that describe the slow motion. Picking them by hand is an art. Good choices exist for well-studied proteins, but for a new protein they can take months, and a poor choice can hide the barrier entirely.

Learned variables can be found from simulation data, but they often work only for the proteins they were trained on. A variable that separates the states of one protein may fail on another with a different fold, and a small error in the variable can change the barrier a lot.

The task is to build an open method that learns a collective variable for a new protein without hand-picking, and to show that it recovers the barrier and timescale on held-out proteins, including proteins from families absent from training.

## Why it matters

Groups that want to run enhanced sampling on a protein for which no good variables are known. They use it on day one to get a starting set of variables, which they then check and refine.

## The benchmark

Status: **needed**.

Use proteins with known end states and reference barriers, and hold out whole families that are absent from training. For each protein, learn the variable from short unbiased simulations, then compare the barrier with the reference. Recover the timescale from a Markov model of unbiased simulations and compare it with the reference. Report results per family.

## What exists today

Learned collective variables have been tried on a number of proteins, and some have found barriers that hand-picked variables missed. Transfer to new families is less well measured, and many results come from a small set of proteins. Open methods with checks on held-out families, and with the timescale recovered, are less common.

## Where to start

Begin with a set of proteins with reference barriers, and split by fold family from the outset. Learn a variable from unbiased data with a simple model first, and check its barrier against the reference on a held-out family. Add the timescale check as a second test. Report the families where the variable fails and what it missed, since that is the most useful result.

## What counts

Meeting all targets earns full credit. Partial credit goes to a method that meets the barrier target on held-out families, even if the timescale target is missed.
