---
id: charm-jet-tagger-light-rejection
title: A charm-jet tagger that rejects light-quark and gluon jets
short: This tool picks out jets that came from charm quarks and throws away the much more common jets from lighter quarks and gluons.
field: particle
tags:
- c tagging
- flavor tagging
- machine learning
- jets
- collider
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Analyses that involve charm quarks, such as searches for the Higgs decaying to charm pairs, could select charm jets with far less background.
target:
- metric: Light-jet rejection (1 divided by the light-jet efficiency) at 30 % charm-jet efficiency, on a held-out simulation generated after the code is frozen
  goal: ≥ 1.2 times the rejection of the baseline tagger supplied by the benchmark
- metric: Inference time per jet on one H100 GPU, for a batch of 10⁵ jets
  goal: ≤ 10 μs per jet
- metric: Agreement of the charm-tagger score with its reference on a fresh sample of 10⁵ jets, measured as the fraction of jets whose score differs by less than 0.01
  goal: ≥ 99 %
compute: A GPU cluster for training and a large simulated sample with labelled charm, bottom and light jets. An attempt is several months of work.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Charm quarks produce jets that are harder to tag than bottom quarks. Their decays happen over a shorter distance, and their signal is more similar to that of lighter quarks and gluons. Yet many analyses need a good charm tag, for example searches for the Higgs boson decaying to a pair of charm quarks, and for studies of charm production.

Light-quark and gluon jets are far more common than charm jets, so even a small rate of wrongly tagged light jets can swamp the signal. A tagger must therefore reject light jets very strongly while keeping most of the charm jets. The reference taggers use neural networks on track and vertex information, and their performance depends on the quality of the simulation used to train them.

The task is to build a charm tagger that rejects light and gluon jets better than the benchmark baseline at a fixed charm efficiency, and that gives results that do not depend strongly on the simulation used.

## Why it matters

Analysts searching for Higgs decays to charm pairs and other charm final states use these taggers to select events. On day one, a group could test the tagger on its own simulated charm sample and compare the light-jet rejection with its current choice.

## The benchmark

Status: **needed**.

Simulated jets from charm, bottom, light quark and gluon origin are generated for training and validation. A separate sample is generated after the code is frozen and used only for the final test. The harness reports light-jet rejection at 30 % charm-jet efficiency, and the agreement between the submitted score and its reference on fresh jets.

Speed is measured on one NVIDIA H100 GPU for a batch of 10⁵ jets.

## What exists today

Current charm taggers in large experiments use deep neural networks on track and vertex information and are well tested in data. Their rejection of light jets is strong, but it depends on the simulation and the pileup level. Research into more robust and faster charm tagging is active, and a tagger that keeps its rejection across different simulations is not yet established.

## Where to start

Begin with a labelled simulated sample and train a baseline tagger that uses track and vertex inputs. Measure the light-jet rejection at a fixed charm efficiency on the held-out sample. Then try better inputs, such as displaced vertices and track impact parameters, and check how the result changes when the simulation is changed. Keep the model small enough for the speed goal, and test it on a sample generated after the code is frozen.

## What counts

A solution meets the target if its light-jet rejection is at least 1.2 times the benchmark baseline at 30 % charm efficiency, and it meets the speed and agreement goals. Partial credit is given for a tagger that beats the baseline on the held-out sample, with the results reported.
