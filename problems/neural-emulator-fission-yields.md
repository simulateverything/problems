---
id: neural-emulator-fission-yields
title: A neural emulator for fragment yields versus excitation energy
short: A learned model that predicts fission product yields from the starting nucleus and its excitation energy, trained on measured data.
field: nuclear
tags:
- fission
- emulator
- machine-learning
- yields
- surrogate
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Reactor analysts could check yields over a whole range of neutron energies for every nucleus in a fuel inventory, in seconds rather than days.
target:
- metric: Held-out cumulative yields, mean absolute error vs measured values for yields above 0.1 %, withheld set kept by benchmark keepers
  goal: ≤ 1 percentage point
- metric: 'Extrapolation check: same error on nuclei with no training neighbour within 5 neutrons, same withheld set'
  goal: ≤ 2 percentage points
- metric: Evaluation time for 10⁴ nuclei with 100 excitation energies each, one 8-core laptop CPU
  goal: ≤ 60 s
- metric: 'Uncertainty: fraction of withheld yields inside the emitted 90 % interval'
  goal: ≥ 85 % and ≤ 95 %
compute: Training on a few thousand measured yield sets, a few GPU-hours per model. Evaluation runs on a laptop CPU.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An emulator is a fast stand-in for a slow model. It learns the pattern from examples, so it can answer quickly for inputs that were never computed. For fission, the inputs are the starting nucleus and the energy it carries, and the outputs are the yields of each fragment. Emulators are only as good as their data. Far from the measured nuclei, they can learn patterns that are wrong. Good emulators therefore respect basic rules, such as yields that add up to the right total, and they report honest uncertainty. The ask is an open, versioned emulator that is tested on data it never saw during training, with a split that holds out whole nuclei and whole systems.

## Why it matters

Nuclear data users need yields for many conditions but can afford only a few full physics runs. On day one, a reactor analyst evaluates yields over a range of neutron energies for every nucleus in a fuel inventory, in seconds.

## The benchmark

Status: **needed**.

Training data come from public measured yield compilations for neutron- and photon-induced fission of actinides and a few lighter systems. Benchmark keepers hold back a blind, held-out set of yield measurements that the author never sees, including several systems with no training neighbours. The harness scores mean error and interval coverage on that set. It times evaluation on a laptop CPU with a fixed input file.

## What exists today

Machine-learned fission yield models appear in research papers and are accurate close to their training data. Their accuracy far from measured nuclei is weaker, and it is rarely tested on withheld data. Few are packaged as open, versioned tools with calibrated uncertainty.

## Where to start

Begin with a simple model, such as gradient-boosted trees or a small multilayer network, using nuclear charge, neutron number, excitation energy and fragment mass as inputs. Build the train and test split by whole nuclei and whole systems, not by random rows. Add physical constraints, such as the right total yield and the symmetries the physics requires. Calibrate uncertainty with an ensemble. Release the trained weights, the training code and the exact data version used.

## What counts

Meeting the target means passing all four lines. Partial credit goes to a model that passes the first line on withheld nuclei, and to a documented release with calibrated intervals even if the extrapolation line is missed.
