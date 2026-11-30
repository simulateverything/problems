---
id: fast-partition-functions-level-densities
title: Fast partition functions and level densities for hot stellar plasmas
short: A quick, accurate way to count the energy states of nuclei at high temperature, which sets how fast many nuclear reactions run in stars and explosions.
field: astrophysics
tags:
- partition functions
- level densities
- nuclear reactions
- stellar plasma
- tables
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Reaction-rate codes and networks could use one accurate, shared set of state counts at any temperature, instead of each code making its own approximations.
target:
- metric: Relative error in partition function versus measured and tabulated level schemes, on a held-out set of nuclei
  goal: ≤ 5 % for temperatures up to 10⁹ K
- metric: Evaluation time for a full chart of nuclei at one temperature, one CPU core
  goal: ≤ 1 s
- metric: Agreement of level densities with a microscopic reference model at high excitation energy, mean log error
  goal: ≤ 0.2 dex
compute: Building the tables needs modest CPU time. Checking them needs access to measured level schemes, which are public.
starting_points:
- name: NNDC (National Nuclear Data Center)
  url: https://www.nndc.bnl.gov
  note: A source of measured level schemes for testing partition functions at low excitation.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a hot star or explosion, a nucleus can be found in many internal energy states. The number of these states, and how they are populated, sets how fast reactions run. The partition function sums over the populated states, and the level density counts states per unit energy.

At low temperature, measured level schemes give a good answer. At high temperature, the number of states is much larger than measured, and models must fill the gap. Different codes use different models, and the choices can change reaction rates by large factors.

The problem asks for a shared, accurate way to compute partition functions and level densities across the full chart of nuclei and the full range of temperatures in stellar plasmas. It must match measured states where they exist, and it must give a smooth extension where they do not.

## Why it matters

Nuclear astrophysicists use these quantities in every rate calculation that depends on thermal excitation. Reaction-rate and network developers need them as an input to their codes.

## The benchmark

Status: **needed**.

Reference data are measured level schemes for nuclei with well-known low-lying states, taken from public nuclear data sources. The benchmark keepers keep a held-out set of nuclei and temperatures that the method is never tuned on. At high excitation energy, the level densities are compared with a microscopic reference model on a grid of nuclei. The harness reports the errors and the evaluation time on the stated CPU core.

## What exists today

Measured level schemes are complete only at low energy, so the partition function is well known at low temperature. Statistical models such as the Fermi gas and microscopic models extend the range. These models disagree at high excitation energy, and their choices are not always documented. Tables used in codes vary in coverage and in treatment of unmeasured states.

## Where to start

Collect the measured level schemes and fit a statistical model to the low-energy part of each nucleus. Join it smoothly to the high-energy model, and check the join on nuclei with measured states at higher energy. Build tables on a temperature grid and check the errors on the held-out set. Compare with a microscopic reference model on a grid of nuclei and record where they disagree. Publish the tables and the code that builds them.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a table that meets the partition-function line for a subset of nuclei, and to a documented set of disagreements with a microscopic model.
