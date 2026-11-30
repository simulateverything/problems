---
id: ei-mass-spectrum-prediction
title: Predicting electron-ionisation mass spectra from molecular structure
short: Predicts the fragment pattern a molecule gives in a mass spectrometer, so that unknown peaks can be matched to likely structures.
field: chemistry
tags:
- mass-spectrometry
- electron-ionisation
- fragmentation
- machine-learning
- identification
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Analysts could search a library of candidate molecules for the one whose predicted fragment pattern matches an unknown sample, including compounds that are not in any library.
target:
- metric: Cosine similarity between predicted and measured electron-ionisation spectra, held-out molecules
  goal: ≥ 0.8
- metric: Fraction of held-out unknowns ranked in the top 10 of a candidate list of 1,000 structures by spectrum match
  goal: ≥ 70%
- metric: Time to predict one spectrum for a 40-atom molecule, one laptop CPU
  goal: ≤ 5 seconds
compute: Training needs a large set of measured spectra and a GPU for a few days. Prediction runs on a laptop CPU.
starting_points:
- name: NIST Chemistry WebBook
  url: https://webbook.nist.gov/chemistry/
  note: Public source of measured spectra for many organic compounds, including mass spectra.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a mass spectrometer, a molecule is broken into fragments. The pattern of fragment masses and intensities is a signature of the molecule. Analysts match unknown spectra against libraries of measured ones, and a compound with no library entry cannot be identified this way.

Breaking a molecule in a predictable way is hard. Fragmentation depends on bond strengths, charges and rearrangements, and the outcome for a new structure is not easy to reason about by hand.

The task is to build a model that predicts electron-ionisation spectra from structure, accurate enough to rank the right candidate high in a list of many structures, and tested on molecules that are held out from training.

## Why it matters

Environmental, forensic and industrial analysts would use it on day one to shortlist candidates for an unknown peak. It turns an unmatched spectrum into a ranked list of structures to confirm with a standard.

## The benchmark

Status: **needed**.

Reference data are measured electron-ionisation spectra from public libraries, with spectra normalised by a fixed rule. The benchmark keepers hold out molecules from chemical families absent in training. Candidate lists of decoy structures are generated for each unknown. The harness reports spectrum similarity and the rank of the correct structure on the stated hardware.

## What exists today

Rule-based fragmentation predictors and learned models exist, and some are used in practice. Their spectra match measured ones well for common chemistry, but they are weaker for rare or rearranged fragments. Few open models are tested on a held-out set with decoy structures.

## Where to start

Start with a single family of molecules with dense measured spectra, such as simple alkyl aromatics. Predict fragment intensities from a learned representation of the structure and score them against measurements. Then test on a family left out of training, with decoy structures. Report which fragment types are missed. Keep the decoy generation fixed, so that rank results are comparable.

## What counts

Meets the target if the similarity and ranking lines both hold on held-out unknowns on the stated laptop. Partial credit goes to a model that ranks the correct structure in the top 10 for most molecules from one family, reported clearly.
