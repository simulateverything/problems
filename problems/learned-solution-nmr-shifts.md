---
id: learned-solution-nmr-shifts
title: Fast NMR chemical shift prediction for organic molecules in solution
short: Predicts the proton and carbon NMR signals of an organic molecule in solution, fast enough to check many candidate structures at once.
field: chemistry
tags:
- nmr
- chemical-shift
- machine-learning
- spectroscopy
- structure-elucidation
difficulty: 34
benchmark: needed
status: open
reviewed: false
unlocks: Organic chemists could match a measured NMR spectrum to a short list of candidate structures in minutes, which is a common and slow step in identifying new products.
target:
- metric: Mean absolute error of predicted proton chemical shifts vs measured solution spectra, held-out molecules
  goal: ≤ 0.2 ppm
- metric: Mean absolute error of predicted 13C chemical shifts vs measured solution spectra, held-out molecules
  goal: ≤ 2 ppm
- metric: Time to predict the full spectrum for a 40-atom molecule, one laptop CPU
  goal: ≤ 10 seconds
compute: Training needs a large set of measured shifts and, for a quantum-based teacher, a cluster of CPUs or GPUs for weeks. Prediction runs on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Nuclear magnetic resonance spectra show how each atom in a molecule sits in its chemical surroundings. Chemists use the shifts to work out structures, and a predicted spectrum is a strong check on a proposed structure. Measured spectra are cheap, but interpreting them for unknown products is slow, and candidate structures are often many.

Prediction by quantum calculation is accurate but takes hours per conformer, and molecules that flex or exchange protons need several conformers averaged together. Empirical rule-based predictors are fast but weak for unusual chemistry.

The task is to build a learned predictor that gives proton and carbon shifts for organic molecules in common solvents, accurate on held-out molecules and fast enough to rank a list of candidates.

## Why it matters

Organic chemists identifying reaction products and natural-product researchers would use it on day one. It ranks candidate structures against the measured spectrum, which narrows the set that needs confirmation.

## The benchmark

Status: **needed**.

Reference data are measured proton and carbon shifts from published solution spectra and public spectral databases, with the solvent recorded. The benchmark keepers hold out a set of molecules from families absent in training. The harness reports mean absolute errors on held-out molecules and timing on one laptop.

## What exists today

Empirical predictors built on additive rules and databases are fast and widely used, but their errors rise for unusual structures. Quantum calculations of shielding with averaging over conformers are accurate but slow. Learned predictors exist, yet few are open and tested on molecules that were held out by family.

## Where to start

Collect measured solution shifts with the solvent recorded for a single chemical family, such as aromatic amines. Represent each atom by its local environment, and train a model on proton and carbon shifts separately. Test on a family left out of training. Compare your errors with a simple additive rule set, so that gains are clear. Report the errors for protons next to heteroatoms separately, since those are hardest.

## What counts

Meets the target if the proton, carbon and timing lines all hold on held-out molecules. Partial credit goes to a predictor that meets the proton line on at least one chemical family, reported with its limits.
