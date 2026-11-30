---
id: gpu-leading-order-phase-space
title: GPU phase-space integration for leading-order multi-leg matrix elements
short: A GPU tool that samples the phase space of high-multiplicity leading-order processes, giving the event weights an event generator needs.
field: particle
tags:
- phase-space
- matrix-elements
- gpu
- monte-carlo-integration
- event-generation
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Leading-order samples with six or more jets could be generated in a fraction of the time, which lets analyses use them for background estimates.
target:
- metric: Total leading-order cross section for a 2 → 6 QCD process against a reference generator at the same settings, relative difference
  goal: ≤ 0.5%
- metric: Unweighting efficiency for 10⁶ events, one H100 GPU
  goal: ≥ 5%
- metric: Wall time to generate 10⁶ unweighted events for the process, one H100 GPU
  goal: ≤ 10 min
compute: Integration and event generation for a few processes. Most work is validation and tuning of the sampling grids.
starting_points:
- name: MadGraph5_aMC@NLO
  url: https://launchpad.net/mg5amcnlo
  note: Leading-order and NLO event generator to use as the reference.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Leading-order event generation starts by sampling the phase space of the outgoing particles, and then evaluating the matrix element at each point. For six or more final-state particles, the phase space is large and the matrix element is sharply peaked in some regions, so simple sampling is inefficient. Adaptive sampling uses grids that learn the peaks during a warm-up run, and the efficiency depends on how well that learning works.

The matrix element itself is cheap on a GPU when it is evaluated in batches, but the adaptive grids are sequential and hard to parallelize. Unweighting, which turns weighted events into unweighted ones, also needs a careful, reproducible scheme.

The ask is a GPU code that integrates a 2 → 6 QCD process, generates unweighted events at a stated efficiency, and matches the cross section of a reference generator.

## Why it matters

Background samples for searches with many jets are generated with leading-order codes at high multiplicity. Cheaper samples let analysts add more events in the tails, where the statistics of searches are limited.

## The benchmark

Status: **needed**.

The reference is an established leading-order generator run with the same process, scales and parton distribution set. The held-out part is a different 2 → 6 process, not used in development, with a reference cross section computed after the code is frozen. The harness compares total cross sections and distributions, measures the unweighting efficiency, and times event generation on one H100 GPU.

## What exists today

Leading-order generators with adaptive phase-space integration, such as MadGraph5_aMC@NLO and Sherpa, are standard for multi-jet processes. GPU versions of the matrix element and of the phase space have been studied, and some show large speed-ups for specific processes. A general GPU generator for arbitrary multi-leg processes with validated unweighting is still a research project.

## Where to start

Integrate a 2 → 3 process with a simple adaptive grid on the GPU, and compare the cross section with a reference generator. Add the unweighting step, and measure the efficiency. Scale up to 2 → 6, and test the sampling efficiency with and without a grid warm-up. Record the time for each step.

## What counts

The tool meets the target if its cross section matches the reference and the unweighting efficiency and timing are met on the held-out process. Partial credit goes to a correct GPU integration of a 2 → 3 process, and to a validated unweighting step on one 2 → 4 process.
