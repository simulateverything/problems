---
id: bottom-jet-tagger-pileup-robust
title: A bottom-quark jet tagger that holds up under heavy pileup
short: This tool decides whether a jet came from a bottom quark, and it keeps working when many extra collisions add clutter to the event.
field: particle
tags:
- b tagging
- flavor tagging
- pileup
- machine learning
- collider
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Analyses of Higgs decays and top quark events could keep their bottom-jet efficiency at high pileup, instead of losing signal as the collision rate goes up.
target:
- metric: Bottom-jet efficiency at a fixed light-jet mistag rate of 1 %, on jets in simulated events with 200 pileup vertices, against the same jets without pileup
  goal: ≥ 70 % with a loss of at most 5 points from the no-pileup case
- metric: Inference time per jet on one H100 GPU, for a batch of 10⁵ jets
  goal: ≤ 10 μs per jet
- metric: Performance on a held-out simulation generated after the code is frozen, reported as the change in the mistag rate at fixed efficiency relative to the no-pileup case
  goal: ≤ 2 % relative
compute: A GPU cluster for training and a large set of simulated jets with and without pileup. An attempt is several months of work, with most of the time spent on training and checking.
starting_points:
- name: Acts
  url: https://github.com/acts-project/acts
  note: Open tracking software; useful for the track and vertex inputs that a tagger depends on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Jets from bottom quarks are important in many searches, because heavy particles such as the Higgs boson often decay to bottom quarks. A bottom quark makes a jet that contains a particle travelling a short distance before it decays. Taggers use this displaced decay, together with the track and vertex information, to decide whether a jet is a bottom jet or a jet from a lighter quark or a gluon.

At high pileup, extra tracks and vertices from other collisions blur these displacements. The tagger then finds it harder to separate bottom jets from the rest, and the efficiency at a given mistag rate falls. Training on samples with pileup helps, but the tagger can then learn features that depend on the pileup level of the sample.

The task is to build a bottom-jet tagger that keeps its efficiency and mistag rate close to the no-pileup values at high pileup, and that runs fast enough for large analyses.

## Why it matters

Physicists studying Higgs decays and top quark production use b tagging to select their events. On day one, an analysis group could run the new tagger on its high-pileup simulation and see the change in signal efficiency compared with its current tagger.

## The benchmark

Status: **needed**.

Simulated jets with bottom, charm and light quark origin are generated with and without pileup, and the harness uses a separate sample generated after the code is frozen. It reports the bottom-jet efficiency at a fixed light-jet mistag rate, and the change from the no-pileup case.

Speed is measured on one NVIDIA H100 GPU for a batch of 10⁵ jets.

## What exists today

Current b-tagging algorithms in major experiments use deep neural networks on track and vertex information, and perform well at the pileup levels of recent runs. Their performance at much higher pileup is being studied, and efficiency falls as the pileup rises. A tagger that keeps efficiency close to the no-pileup value at the highest pileup levels is not yet established.

## Where to start

Start from a standard simulated sample with bottom, charm and light jets, with and without pileup. Train a baseline tagger and measure how its efficiency drops with pileup. Then add features that are less sensitive to pileup, such as track timing where available, or pileup-corrected vertex information, and check that the tagger does not learn the pileup level of its training sample. Finally, test the tagger on a held-out sample generated after the code is frozen.

## What counts

A solution meets the target if its efficiency at 1 % mistag is at least 70 % and loses at most 5 points from the no-pileup case, and it meets the speed and held-out goals. Partial credit is given for a tagger that improves on a standard baseline at high pileup, with the results reported.
