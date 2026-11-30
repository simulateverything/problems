---
id: raman-intensity-learned-model
title: Learned Raman spectra, including intensities, for molecules
short: Predicts a molecule's Raman spectrum, peak positions and strengths, without running a full quantum calculation for each molecule.
field: chemistry
tags:
- raman
- spectroscopy
- polarizability
- machine-learning
- vibrational
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Materials and pharmaceutical teams could predict a Raman fingerprint for a candidate molecule before synthesis, and check it against measured spectra of their product.
target:
- metric: Mean absolute error of Raman peak positions vs measured spectra, held-out molecules
  goal: ≤ 15 cm⁻¹
- metric: Mean absolute error of relative peak intensities vs measured spectra, held-out molecules, after the same normalisation
  goal: ≤ 20% of the strongest peak
- metric: Time to predict one spectrum for a 40-atom molecule, one laptop CPU
  goal: ≤ 1 minute
compute: Training needs polarizability derivatives for many molecules, generated with a quantum code, and a GPU for training. Prediction runs on a laptop CPU.
starting_points:
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open-source quantum chemistry code that can generate the polarizability data for training.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Raman spectroscopy measures light scattered by molecular vibrations. It complements infrared spectroscopy, because it is strong for symmetric bonds and for water-based samples. Raman peaks are easy to measure, but their strengths depend on how the molecule's polarizability changes as it vibrates. That quantity is hard to predict without a quantum calculation.

A direct quantum calculation of Raman intensities for each candidate is slow, and it becomes a bottleneck when a team must compare many structures.

The task is to build a learned model that predicts both peak positions and relative intensities for molecules, using quantum data for training, and to show it matches measured spectra on molecules it has not seen.

## Why it matters

Pharmaceutical and materials chemists would use it on day one to match measured Raman spectra of a new product with predicted structures. Forensic and quality-control laboratories would use it to flag unexpected compounds.

## The benchmark

Status: **needed**.

Reference data are measured Raman spectra for organic molecules from published and public databases, with peaks extracted by a fixed procedure. Polarizability training data come from a quantum reference code. The benchmark keepers hold out molecules that share no close analogues with the training set. The harness reports peak and intensity errors on the stated hardware.

## What exists today

Harmonic quantum calculations give Raman intensities for small molecules, and open codes can do them. Their peak positions need scaling and their cost rises quickly with size. Learned models for Raman are less common than for infrared, and few are tested on held-out chemical families.

## Where to start

Generate polarizability derivatives for a few hundred small molecules with an existing quantum code. Train a model on these and test it on measured spectra of molecules that are not in the training set. Start with rigid molecules, where peaks are clean. Use the same normalisation for predicted and measured intensities. Report intensity errors separately from position errors.

## What counts

Meets the target if the position, intensity and timing lines all hold on held-out molecules. Partial credit goes to a model that meets the position line but reports intensities only qualitatively, stated clearly.
