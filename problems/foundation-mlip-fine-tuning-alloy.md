---
id: foundation-mlip-fine-tuning-alloy
title: Fine-tuning a general-purpose potential to a new alloy from few structures
short: A way to adapt a large, pre-trained atomic model to one new alloy using only a few dozen quantum calculations.
field: materials
tags:
- foundation-models
- fine-tuning
- machine-learned-potentials
- transfer-learning
- alloys
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: A metallurgist could take a broad atomic model and specialise it to their own alloy in an afternoon, skipping the months of data generation that a model trained from scratch needs.
target:
- metric: Mean absolute energy error against DFT, blind set of 300 alloy structures not used in fine-tuning
  goal: ≤ 5 meV per atom
- metric: Mean absolute force error against DFT, same blind set
  goal: ≤ 0.08 eV/Å
- metric: Error in vacancy formation energy and stacking-fault energy against DFT, 20 blind cases
  goal: ≤ 0.1 eV
- metric: Fine-tuning wall time on one H100 GPU, starting from a general pre-trained model with at most 50 new DFT structures
  goal: ≤ 6 h
compute: About 50 new DFT structures, each a few CPU-hours, plus one GPU for hours of training. Forgetting checks add a short evaluation run.
starting_points:
- name: MACE
  url: https://github.com/ACEsuit/mace
  note: Training and fine-tuning code for machine-learned potentials of this kind.
- name: Materials Project
  url: https://materialsproject.org
  note: A public source of DFT structures that can seed the general model's check set.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Large pre-trained atomic models learn general chemistry from many structures across the periodic table. They are useful starting points, but their accuracy on one specific alloy can be lower than needed. A model trained from scratch for that alloy needs far more quantum data than most teams can afford. Fine-tuning, which continues training on a small new dataset, is the usual shortcut, but it can erase general knowledge or overfit the few structures used.

This problem asks for a reliable fine-tuning procedure for a chosen alloy. Starting from a general model, it should use at most 50 new DFT structures to reach the accuracy goals below. It should also keep the general model's behaviour on other chemistry, which is checked on a separate set of simple molecules and crystals.

The hard part is choosing which structures to compute and how far to move the weights, so that gains on the alloy do not cost accuracy elsewhere.

## Why it matters

Alloy developers screening new compositions need accurate models quickly. On day one they would fine-tune once per alloy family and run molecular dynamics for phase stability or mechanical properties, without building a new dataset for each composition.

## The benchmark

Status: **needed**.

Reference labels are DFT with the same settings as the general model's training data, for one alloy family such as a ternary titanium alloy, sampled from molecular dynamics and random structures. Fine-tuning uses at most 50 structures, chosen before testing. The blind set of 300 alloy structures and the 20 vacancy and stacking-fault cases are generated after the code is frozen and labelled by the benchmark keepers. A separate check on 100 general structures measures forgetting. Reference hardware is one H100 GPU.

## What exists today

Several large pre-trained atomic models have been released with open weights, and some of their codes support fine-tuning. Reports show that fine-tuning can improve accuracy on a target system, but results vary widely with the choice of data and training settings, and forgetting is rarely measured. A reliable, benchmarked recipe for metal alloys with few structures is not yet established.

## Where to start

Start with an open pre-trained model and one binary alloy, using 50 DFT structures chosen by a simple rule, such as a spread of volumes and temperatures. Hold out 30 structures from the start. Compare full fine-tuning with a version that freezes the early layers. After each run, measure forgetting on a general set. Then add active selection of structures, as in the training-set problem. Keep every run and setting in a log so results can be reproduced.

## What counts

A solution meets the target if all accuracy goals hold on the blind set with at most 50 new DFT structures, and the forgetting check passes. Partial credit goes to a fine-tuned model that beats the general model on the alloy without a forgetting check, or to one that meets the energy goal for a single binary alloy.
