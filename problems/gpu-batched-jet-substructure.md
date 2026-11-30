---
id: gpu-batched-jet-substructure
title: A batched GPU code for jet grooming and substructure variables
short: This tool cleans up the inside of jets and measures their shape on a graphics chip, so that many jets can be checked at the same time.
field: particle
tags:
- jet substructure
- grooming
- gpu
- collider
- boosted jets
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Analysis of boosted heavy particles, such as top quarks or Higgs bosons decaying into jets, could run on whole datasets in minutes instead of hours.
target:
- metric: Maximum relative difference from the reference soft-drop groomed mass and N-subjettiness values, on 10⁵ fresh simulated jets
  goal: ≤ 10⁻⁶
- metric: Wall time for 10⁶ jets of about 100 constituents each, one H100 GPU
  goal: ≤ 10 s
- metric: Wall time for the same jets on one 64-core CPU node
  goal: ≤ 120 s
compute: One GPU workstation and a sample of simulated jets. An attempt is a few weeks of work plus GPU testing.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A jet is a spray of particles from one quark or gluon. Some jets come from heavy particles, such as top quarks or Higgs bosons, that decay into several smaller sprays inside one jet. To find those decays, physicists use grooming methods that strip out soft, wide-angle radiation, and substructure variables that measure how the energy is spread inside the jet.

These methods are simple to describe but expensive to run on large samples. Each jet has to be reclustered, groomed and measured, and the reference codes run one jet at a time on CPUs. Analyses of boosted objects therefore need large amounts of CPU time just to rerun the same calculations with new settings.

The task is to write a GPU code that runs soft-drop grooming and N-subjettiness on many jets at once. The results must match the reference to very high precision, so that a physics result does not depend on which code was used.

## Why it matters

Analysts searching for new heavy particles use these variables to tag boosted decays. On day one, a group could run its full selection of boosted jets on a GPU and compare the groomed masses with the reference code for the same events.

## The benchmark

Status: **needed**.

The reference is the FastJet contrib implementation of soft-drop grooming and N-subjettiness, run on a fixed set of simulated jets generated after the code is frozen. The harness compares groomed masses and substructure values jet by jet, and reports the largest relative difference.

Speed is measured on one NVIDIA H100 GPU and on one 64-core CPU node, using the same jet sample.

## What exists today

The FastJet contrib reference code is accurate and widely used, but it processes jets on CPUs one at a time. Some experiments have their own grooming and substructure code, which is tuned to their software and not always available outside the collaboration. Public batched GPU versions of these variables are limited, so a clean, checked GPU implementation is still missing.

## Where to start

Start from the reference implementation and build a test that compares every output value on the same jets. Then parallelise across jets first, since that is the simplest source of speed. Next, look at the inner loops that compare constituent pairs and check where round-off differences appear. A useful first milestone is correct groomed masses on a small sample. After that, optimise memory access so that many jets are processed together, and measure timing for jets with different numbers of constituents.

## What counts

A solution meets the target if it matches the reference to a relative difference of 10⁻⁶ or better and meets the GPU timing goal. Partial credit is given for a correct CPU batch version, and for a GPU code that matches on all jets but misses the timing goal.
