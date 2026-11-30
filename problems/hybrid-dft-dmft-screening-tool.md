---
id: hybrid-dft-dmft-screening-tool
title: A screening tool for DFT-plus-DMFT correlation strength
short: A fast tool that flags which compounds are strongly correlated enough to need DMFT, so that expensive calculations go to the right materials.
field: quantum-matter
tags:
- screening
- correlation-strength
- dft-plus-dmft
- materials-discovery
- classification
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Materials groups could sort a long list of candidate compounds and spend their DMFT compute only on those that need it.
target:
- metric: Agreement with the DFT-plus-DMFT verdict (strongly correlated or not) on a held-out set of 40 compounds, fraction correct
  goal: ≥ 85%
- metric: Wall time per compound on top of a standard density functional calculation, one 16-core CPU node
  goal: ≤ 5 min
- metric: Number of strongly correlated compounds in the held-out set that the tool misses
  goal: ≤ 2
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few minutes per compound on a CPU node, after the density functional step. Training data needs earlier DMFT runs.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Open density functional code that produces the inputs for the screening step.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Some materials are weakly correlated, and standard density functional theory describes them well. Others have d or f electrons that repel each other strongly, and need DMFT. Running DMFT on every candidate is too slow, so researchers need a quick way to sort them.

Simple rules, such as a bandwidth or a count of localised states, miss many cases. The right answer depends on details that a fast rule may not capture. A wrong label means either wasted compute or a missed strongly correlated material.

The task is to build a screening tool that reads the output of a density functional calculation and labels each compound as strongly or weakly correlated. It must be checked on held-out compounds with verdicts from full DFT-plus-DMFT runs.

## Why it matters

Materials scientists with long candidate lists would use it on day one to choose which compounds get a full DMFT calculation, which saves most of the compute for the cases that need it.

## The benchmark

Status: **needed**.

The reference verdicts come from full DFT-plus-DMFT calculations on 40 compounds, labelled by a fixed rule on the spectral weight. The benchmark keepers hold out a set of compounds after the tool is frozen, and generate their verdicts with the same reference workflow. Reference hardware is one 16-core CPU node. The harness reports the accuracy, the missed cases and the time per compound.

## What exists today

Rules based on bandwidth and orbital filling are used as first guides, and they work for simple cases. DFT-plus-DMFT is the reference for correlation strength but is too expensive for broad screening. No open screening tool is validated against a held-out set of full DMFT verdicts.

## Where to start

Collect a set of compounds with known DFT-plus-DMFT verdicts from the literature or from your own runs. Compute simple features from the density functional output, such as the bandwidth and the occupancy of the localised orbitals. Train a small, interpretable classifier and check it with cross-validation. Freeze it, and test it on a held-out set.

## What counts

Meets the target if the accuracy and missed-case lines hold on the held-out set and the time line is met. Partial credit goes to a classifier that is above 75% on a training split and to a tool that runs on a full screening list without manual input.
