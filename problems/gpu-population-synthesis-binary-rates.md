---
id: gpu-population-synthesis-binary-rates
title: GPU population synthesis code for merging compact-object binaries
short: A fast simulator that evolves millions of star pairs at once and predicts how often they end as merging black holes or neutron stars.
field: astrophysics
tags:
- population synthesis
- binary stars
- compact objects
- gpu
- merger rates
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Merger-rate predictions could be recomputed each time the binary physics changes, so that a whole range of assumptions can be tested against detector rates within a day.
target:
- metric: Agreement of predicted merger rates per binary type with a reference population synthesis code run on the same initial population, relative difference
  goal: ≤ 5 %
- metric: Wall time for 10⁷ binaries through the standard evolution, one H100 GPU
  goal: ≤ 1 hour
- metric: Agreement of the final compact-object mass distribution with the reference code, maximum Kolmogorov-Smirnov distance
  goal: ≤ 0.02
compute: A single population of ten million binaries takes about an hour on a GPU. Validation needs reference runs on a CPU cluster.
starting_points:
- name: COMPAS
  url: https://github.com/TeamCOMPAS/COMPAS
  note: An open population synthesis code for compact-object binaries, a natural reference for this check.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most of the black hole and neutron-star mergers that detectors see started as pairs of stars. Their paths depend on mass transfer, on the common-envelope phase when one star swells around its partner, on supernova kicks, and on tides. Predicting the population of mergers means following each binary through these stages.

Population synthesis codes do this by sampling many binaries and evolving them with simple rules. Running them is slow on a single processor, and each change to the physics means a new run. Many groups therefore explore only a few variants.

The problem asks for a population synthesis code that runs on graphics cards and reproduces a reference code on the same initial population. It must predict merger rates and compact-object masses accurately, and it must be fast enough that a full study takes hours, not weeks.

## Why it matters

Gravitational-wave astronomers use these predictions to interpret merger rates and mass distributions. Stellar physicists use them to test whether their binary rules explain what is observed.

## The benchmark

Status: **needed**.

Reference results come from a public population synthesis code run on the same sampled initial population. The benchmark keepers hold back a set of initial conditions and a set of physics variants, chosen after the code is frozen, for the accuracy check. The harness compares merger rates and final mass distributions on that set, and times one large run on the stated GPU.

## What exists today

Several population synthesis codes are used in the field, and they run on CPUs with varying levels of detail. Their predictions for merger rates differ by large factors depending on the assumptions, and groups often run them on clusters for days. GPU versions of such codes are rare, and comparisons between codes are made in only a few published studies.

## Where to start

Choose a reference code with a clear set of rules and generate a standard initial population. Port the simplest stages to the GPU first, such as the wind and kick rules, and then the binary evolution steps, batching over binaries. After each stage, compare with the reference on the same population and fix any differences. Test on held-back variants and publish the code with the comparison.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a code that meets the rate line for one binary type, and to a documented stage-by-stage comparison with the reference.
