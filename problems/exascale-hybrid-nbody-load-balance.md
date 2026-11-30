---
id: exascale-hybrid-nbody-load-balance
title: An exascale N-body code with dynamic load balancing
short: A gravity code that spreads particles across thousands of GPUs and moves work around as the structure changes, so no machine part sits idle.
field: cosmology
tags:
- n-body
- exascale
- load-balance
- parallel
- gpu
difficulty: 86
benchmark: needed
status: open
reviewed: false
unlocks: Cosmology surveys could use simulations matched to the full volume they observe, which would shrink the gap between theory and data.
target:
- metric: Strong-scaling efficiency from 64 to 4096 GPUs on a fixed 10¹¹-particle clustered problem, GPU nodes of the same type
  goal: ≥ 60%
- metric: Load imbalance across ranks at the end of a run, measured as maximum over mean work
  goal: ≤ 1.1
- metric: Halo mass function error vs a validated reference code at the same box size, mass range above 10¹³ solar masses
  goal: ≤ 1%
- metric: Restart from a checkpoint reproduces the same halo catalog, compared particle by particle
  goal: 'pass/fail: identical catalog'
compute: Many thousands of GPUs for the full scaling runs. Development uses smaller allocations and a scaled model of the full problem.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Simulations of the whole observable universe need many machines working together. Particles and their forces are split between GPUs, and the forces must be exchanged between neighbours at each step. As structure grows, some parts of the box hold far more particles than others. Those busy parts slow the whole run while the rest wait.

Balancing the load means moving particles between GPUs as the clustering changes. That movement costs communication, and the cost itself can dominate at large scale. The code must also keep results the same after a restart, which is hard when work is reshuffled between runs.

The ask: an N-body code that scales to thousands of GPUs, keeps the work balanced during the run, and restarts from checkpoints with identical halo catalogs.

## Why it matters

Survey teams need simulations at the full size of their data to test their analysis. On day one, a group would run one large box at the scale of a survey and use it to check a set of cosmological estimators.

## The benchmark

Status: **needed**.

The reference is a validated code run on a smaller box where its results can be checked. Scaling runs use a fixed clustered problem of 10¹¹ particles, with initial conditions generated from seeds chosen after the code is frozen. The harness reports strong-scaling efficiency from 64 to 4096 GPUs, the load imbalance at the end of the run, the halo mass function error, and a restart test that compares halo catalogs particle by particle.

## What exists today

Large gravity codes run on the biggest supercomputers and have shown good scaling on many machines. Dynamic load balancing is used in several of them, but its cost at the largest scales is not always reported. Restart reproducibility is often checked only for small runs. Porting to new GPU hardware usually takes a large engineering effort, which slows the spread of these codes to other facilities.

## Where to start

Start with a code that runs well on a few hundred GPUs and measure where the time goes at each step. Add domain decomposition with a simple balance rule, then test a more careful rule on a scaled model. Measure the communication cost of each rebalance, and set how often to rebalance. Build the restart test early so that checkpoint problems are caught in small runs. Scale up in stages and record the efficiency at each stage.

## What counts

A solution meets the target when the scaling, imbalance, halo mass function and restart lines are all met. Partial credit goes to a code that meets the restart and halo lines at a smaller GPU count, or one that meets the scaling line without the imbalance line.
