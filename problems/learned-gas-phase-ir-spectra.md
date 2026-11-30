---
id: learned-gas-phase-ir-spectra
title: Learned infrared spectra for small molecules from structure alone
short: Predicts the infrared absorption spectrum of a molecule from its structure in seconds, using a model trained on measured spectra.
field: chemistry
tags:
- infrared
- spectroscopy
- machine-learning
- vibrational
- surrogate
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Chemists could check a proposed structure against an unknown sample's infrared spectrum on a laptop, before ordering new measurements.
target:
- metric: Mean absolute error of predicted band positions vs measured gas-phase infrared spectra, held-out organic molecules
  goal: ≤ 15 cm⁻¹
- metric: Spectral similarity score vs measured spectra on held-out molecules, using a stated cosine or overlap measure
  goal: ≥ 0.9
- metric: Time to predict one spectrum for a 40-atom molecule, one laptop CPU
  goal: ≤ 1 second
compute: Training needs a few thousand measured spectra and a single GPU for a day or two. Prediction runs on a laptop CPU.
starting_points:
- name: NIST Chemistry WebBook
  url: https://webbook.nist.gov/chemistry/
  note: Public source of measured gas-phase infrared spectra for many organic compounds.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Infrared spectroscopy shows which chemical groups a molecule contains. A spectrum is a fingerprint of the molecule's vibrations. Identifying an unknown sample means comparing its spectrum with a library, and that library covers only a fraction of known molecules.

Predicting spectra from structure is the classic route to fill the gap. Quantum calculations of vibrations are accurate, but they take hours for a medium-sized molecule, and their band positions still need empirical scaling to match measurements.

The task is to build a learned model that takes a molecular structure and returns a predicted infrared spectrum, fast enough for screening and accurate enough to match measured bands on molecules it has not seen.

## Why it matters

Analytical chemists and reaction chemists would use it on day one to rank candidate structures against a measured spectrum from their own sample. Teams that run quality control on chemical stock would use it to flag unexpected products.

## The benchmark

Status: **needed**.

Reference data are measured gas-phase infrared spectra from a public database, with band positions and intensities extracted by a fixed procedure. The benchmark keepers hold out a set of molecules, including molecules from families absent in training. The harness reports band-position error and spectral similarity on held-out molecules, and timing on one laptop CPU.

## What exists today

Harmonic quantum calculations predict infrared spectra for small molecules with systematic errors that are corrected by empirical scale factors. Learned models exist for specific classes of molecule and for some tasks. Few general models are open and tested on a held-out set spanning many chemical families.

## Where to start

Begin with a single class of molecules, such as alcohols or aromatic ketones, where measured spectra are dense. Represent each structure with a method that encodes bonds and local environments. Train against band positions first, then intensities. Test on a family left out of training. Report where the model fails, such as for strongly hydrogen-bonded or charged species.

## What counts

Meets the target if the band-position and similarity lines both hold on held-out molecules on the stated laptop. Partial credit goes to a model that meets the band-position line for at least one chemical family, reported with its limits.
