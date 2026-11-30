---
id: fast-mean-field-model-of-spiking-networks
title: Fast mean-field models that match spiking networks
short: A reduced model that predicts the average activity of a spiking network in a small fraction of the time, so that whole-brain studies can run.
field: neuroscience
tags:
- mean-field
- neural mass
- reduced model
- spiking network
- fast simulation
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could scan thousands of model settings for a brain region in a day, and check only the best few with full spiking simulations.
target:
- metric: Mean firing rate error against full spiking networks in NEST, across a held-out grid of input strengths and connectivity values
  goal: ≤ 5% relative error
- metric: Agreement on whether the network oscillates, over held-out parameter settings, model against spiking network
  goal: ≥ 95% of settings
- metric: Wall time for a 10-second run of a 100-region network, one 8-core laptop CPU
  goal: ≤ 10 s
compute: Mostly CPU work. Generating the reference spiking runs takes CPU-days on a cluster, and developing the reduced model takes a few weeks on a laptop.
starting_points:
- name: NEST
  url: https://github.com/nest/nest-simulator
  note: Provides the spiking network reference runs.
- name: The Virtual Brain
  url: https://github.com/the-virtual-brain/tvb-root
  note: A widely used framework for neural mass models, and the usual fast-model baseline.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A spiking network can contain millions of neurons, and simulating one brain region in full detail is slow. Neural mass and mean-field models describe the average activity of a population of neurons with a few equations. They are fast, but they often fail to match the spiking network when activity becomes synchronised, bursty or oscillating. They are also usually tuned for each region.

The problem is to derive or learn a reduced model that tracks the average firing and the onset of oscillations of a given spiking network, across a wide range of inputs and connectivity. The reduced model should also say where it stops being valid.

A tool that does this lets researchers screen many settings before running the detailed model, which saves most of the computer time.

## Why it matters

Whole-brain modellers and researchers who study epilepsy or sleep rhythms use reduced models to scan parameters. A modeller would use the tool on day one to scan hundreds of coupling settings in an afternoon, and then check the best few with spiking simulations.

## The benchmark

Status: **needed**.

The reference is NEST spiking network simulations of published cortical circuit models, run for a fixed simulation length with fixed random seeds. The held-out part is parameter settings, such as input strength, connectivity and delays, chosen by the benchmark keepers after the reduced model is frozen. The harness compares mean rates, oscillation onset and time-course error, and reports runtime on one 8-core laptop CPU.

## What exists today

Neural mass models in The Virtual Brain and similar frameworks are fast and widely used, and mean-field theories for simple spiking networks are well studied. They are often accurate near the settings they were derived for. Their predictions in synchronised or strongly driven regimes are less reliable, and the open tools do not provide a general reduced model with a stated range of validity.

## Where to start

Start with one population of excitatory and inhibitory neurons, and compare a standard mean-field equation with NEST across the input grid. Then add a learned correction term, fitted on training settings and tested on held-out ones. Mark the regions where the correction is large as low confidence. Extend to a few coupled populations before attempting whole regions.

## What counts

Meets the target if the rate, oscillation agreement and speed lines pass on the held-out settings. Partial results earn credit for accurate prediction in one population, or for a validity map that correctly flags the regions where the model fails.
