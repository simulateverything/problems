---
id: coarse-grained-condensate-phase-diagrams
title: Predicting when disordered proteins condense into droplets
short: A simulation model that predicts which protein sequences form liquid droplets in cells, and at what concentration.
field: biology
tags:
- phase separation
- condensates
- coarse-grained
- disordered proteins
difficulty: 65
benchmark: needed
status: open
reviewed: false
unlocks: Cell biologists and drug teams could screen sequences for droplet formation before testing them in cells, and design mutations that switch droplets on or off.
target:
- metric: Critical concentration for phase separation of held-out sequences, against measured saturation concentrations
  goal: within a factor of 3 for at least 70% of sequences
- metric: Predicted direction of change in droplet formation for single-residue mutations, against measured effects
  goal: ≥ 80% correct direction
- metric: Wall time to estimate one phase diagram, one H100 GPU
  goal: ≤ 4 h
compute: Building the model needs thousands of GPU-hours of simulations across many sequences. A single prediction should take hours.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Widely used open molecular simulation code that supports coarse-grained models.
- name: DisProt
  url: https://disprot.org
  note: Source of disordered region annotations for choosing test sequences.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Some proteins, especially ones with long disordered stretches, gather into liquid-like droplets inside cells. These condensates help organise cell compartments and are involved in many diseases. Whether a sequence forms droplets, and at what concentration, depends on the pattern of charged, sticky and flexible residues along its chain.

Simulating droplets at full atomic detail is far too slow for this. Coarse-grained models, which treat each residue as one or a few beads, are cheaper, but they must still reproduce the balance of interactions that sets the concentration. Small changes in the model can shift the predicted boundary a lot, and tuning is often done one protein at a time.

The problem asks for a coarse-grained model and a fast method that takes a sequence and predicts its critical concentration and how single mutations change it. The model should transfer to sequences it was not tuned on, and should be quick enough to screen many variants.

## Why it matters

Biophysics and drug discovery groups studying condensate-linked diseases want to know which variants change droplet behaviour. On day one, a team would run a list of patient mutations and flag the ones predicted to shift droplet formation for follow-up experiments.

## The benchmark

Status: **needed**.

Reference values are measured saturation concentrations and mutational effects for sequences from published phase separation studies. Sequences are split by family, so the model is tested on proteins that did not set its parameters. A blind set of recently measured sequences, held by the benchmark keepers, gives the final score. Reference hardware is one H100 GPU, and the harness reports both accuracy and runtime.

## What exists today

Coarse-grained residue models and sequence-based predictors exist and are open, and several reproduce qualitative trends in known sequences. Quantitative agreement with measured concentrations is often loose, and the direction of mutational effects is not reliable across families. Most published models were tuned on a small set of proteins, and transfer to new sequences is still limited.

## Where to start

Build a residue-level model with charge, aromatic and hydropathy terms, and tune its parameters on a training split. Use slab simulations or free energy estimates in a LAMMPS-style code to read off the coexistence concentration. Speed up the screen by training a surrogate on the simulated phase diagrams. Validate on families unseen during tuning.

## What counts

Full credit needs the concentration and mutation targets on the blind set, with the runtime target on one H100. Partial credit goes to a model that meets the concentration target on held-out families but misses the mutation-direction target.
