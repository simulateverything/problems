---
id: coarse-grained-protein-folding-model
title: A coarse-grained protein model that matches all-atom folding
short: A simplified protein model that is far cheaper than an atom-by-atom one, while still giving the folding behaviour that the detailed model gives.
field: biology
tags:
- coarse-grained
- protein folding
- simplified model
- molecular dynamics
- free energy
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Slow processes such as folding or large domain motions could be simulated for much longer, which would open studies that are out of reach now.
target:
- metric: Folding free energy of 30 held-out small proteins vs the all-atom reference simulations, same conditions
  goal: MAE ≤ 1 kcal/mol
- metric: Folding and unfolding rates of 15 held-out proteins vs experiment or the all-atom reference
  goal: within a factor of 3 for ≥ 80% of proteins
- metric: Speed-up over an all-atom simulation of the same protein, one H100 GPU
  goal: ≥ 100×
- metric: Licence
  goal: OSI-approved, parameters and code public
compute: Parameter fitting needs thousands of GPU-hours for all-atom reference runs. Each validation protein needs a few GPU-days.
starting_points:
- name: GROMACS
  url: https://github.com/gromacs/gromacs
  note: A simulation engine that can run both detailed and coarse-grained models.
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: A GPU engine that supports custom coarse-grained potentials.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many protein questions depend on slow motions, such as folding, or the opening of a large domain. An all-atom simulation sees these only rarely. Coarse-grained models group several atoms into one bead, which makes each step much cheaper, but the bead model can give the wrong folding behaviour if it is not carefully designed.

The trade-off is hard to control. A model that is easy to fold can reach the right fold for the wrong reasons, and one that is accurate for stable folds may miss the transition states that set the rate. Checking against all-atom references is expensive, and the test set must be wide enough to be meaningful.

The task is to build an open coarse-grained protein model that matches all-atom folding free energies and rates on held-out proteins, at a cost far below an atom-by-atom run.

## Why it matters

Biophysicists and drug designers who need the timescale of folding or large domain motion, and who can accept a simpler model for those questions. They use it on day one to screen many sequences or conditions for folding behaviour before running detailed simulations on the few that matter.

## The benchmark

Status: **needed**.

Use all-atom reference simulations of small proteins, with the same conditions, and hold out a set of proteins that was not used in fitting. Compare the folding free energies and rates with the references or with experiment. Time one all-atom run and the coarse-grained run for the same protein on one H100.

## What exists today

Coarse-grained protein models are widely used for large systems, and some reproduce folds well. Their folding rates and free energies are often approximate, and the transition states are less reliable than the native structure. Open models with documented checks on held-out folding free energies and rates are fewer.

## Where to start

Start from a standard coarse-grained model and measure its folding free energies on a few small proteins against all-atom references. Refit the bead interaction terms to the free energies, and check the rates on a held-out set. Keep the number of fitting parameters small so the model does not memorise the training proteins. Report the proteins where the model fails and the reason.

## What counts

Meeting all targets earns full credit. Partial credit goes to a model that meets the folding free energy target on held-out proteins, even if the rate target is missed.
