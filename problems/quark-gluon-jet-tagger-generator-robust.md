---
id: quark-gluon-jet-tagger-generator-robust
title: A quark versus gluon jet tagger that does not depend on the simulator
short: This tool tells apart jets that started from a quark from jets that started from a gluon, and gives the same answer whichever simulation program made the events.
field: particle
tags:
- quark gluon
- jet tagging
- generator robustness
- machine learning
- collider
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Searches and measurements could use quark-gluon separation without a large systematic uncertainty from the choice of simulation program.
target:
- metric: Gluon-jet rejection at 50 % quark-jet efficiency, on a held-out simulation generated after the code is frozen
  goal: ≥ the benchmark baseline's rejection, reported with the baseline value
- metric: Change in the quark-jet efficiency at fixed gluon-jet efficiency when the tagger is applied to a second, independent simulation program that the tagger did not see in training
  goal: ≤ 3 % relative
- metric: Inference time per jet on one 64-core CPU node, for a batch of 10⁶ jets
  goal: ≤ 5 μs per jet
compute: A GPU cluster for training and simulated quark and gluon jets from at least two independent simulation programs. An attempt is several months of work, mostly on the simulation and checks.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Jets from quarks and gluons look different inside. Gluon jets tend to contain more particles, spread more widely, and have softer fragments. This makes them useful to tell apart in many analyses, from searches for new particles to tests of the strong force. The separation is powerful but imperfect, because the fragmentation of quarks and gluons is only described by models in the simulation.

Different simulation programs use different models for this step. A tagger trained on one program can therefore give different efficiencies on the same physics when run on another, and that difference becomes a systematic uncertainty in the measurement. Reducing this dependence is as important as improving the raw separation.

The task is to build a quark-gluon tagger whose performance does not change much between simulation programs, while still rejecting gluon jets well on the benchmark sample.

## Why it matters

Analyses that need to separate quark and gluon jets use the tagger to select events and to measure their composition. On day one, a team could apply the tagger to its simulated events from two programs and check the size of the difference in efficiency.

## The benchmark

Status: **needed**.

Quark and gluon jets are generated with at least two independent simulation programs. The tagger is trained on one program and tested on a separate, held-out sample from the same program and on a second program that it does not see in training. The sample is generated after the code is frozen. The harness reports gluon rejection at 50 % quark efficiency, and the change in quark efficiency between the two programs.

Speed is measured on one 64-core CPU node for a batch of 10⁶ jets.

## What exists today

Quark-gluon taggers based on jet shape and neural networks are in use, and they are good at separating the two in the simulation they are trained on. Several studies have shown that their efficiencies differ between simulation programs by amounts that matter for precision measurements. Methods that reduce this difference are still at an early stage, and a tagger that is checked across several programs is not yet standard.

## Where to start

Generate a sample of quark and gluon jets with two independent simulation programs and train a baseline tagger on one of them. Measure its rejection on the held-out sample and its efficiency on the second program. Then try inputs that are less sensitive to fragmentation models, and training methods that penalise differences between programs. Keep the tagger simple enough for the speed goal, and test it on a sample generated after the code is frozen.

## What counts

A solution meets the target if its gluon rejection matches the baseline, its cross-program efficiency change is at most 3 % relative, and it meets the speed goal. Partial credit is given for a tagger that reduces the cross-program difference below the baseline, even if its rejection is lower, with both numbers reported.
