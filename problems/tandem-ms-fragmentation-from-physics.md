---
id: tandem-ms-fragmentation-from-physics
title: Tandem mass spectra from first-principles fragmentation pathways
short: Predicts which fragments a molecule gives in a tandem mass spectrometer by calculating the energy of each breakup path, not by matching patterns.
field: chemistry
tags:
- tandem-mass-spectrometry
- fragmentation
- reaction-pathways
- quantum-chemistry
- identification
difficulty: 82
benchmark: needed
status: open
reviewed: false
unlocks: Mass spectrometrists could explain why a fragment appears, and predict spectra for molecules that have no measured library entry at all.
target:
- metric: Fraction of the major measured fragments in tandem spectra of held-out molecules that the method predicts within the top set of pathways
  goal: ≥ 75%
- metric: Relative intensity error of predicted vs measured major fragments, held-out molecules
  goal: ≤ 25%
- metric: Wall time for one predicted tandem spectrum for a 30-atom protonated molecule, one 64-core CPU node
  goal: ≤ 1 day
compute: Each predicted spectrum needs many barrier and energy calculations along candidate pathways. Cost is set by the number of pathways explored and the quantum method used.
starting_points:
- name: xtb
  url: https://github.com/grimme-lab/xtb
  note: Open semi-empirical code that could screen fragmentation pathways quickly.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In tandem mass spectrometry, a chosen ion is broken apart and the pieces are measured. Which pieces form depends on the energies of the breakup paths, including rearrangements that move atoms around. Those paths are hard to guess by pattern alone, and new molecules often give spectra no library has seen.

Quantum calculations of pathways and barriers can give an answer from first principles. They must search many candidate paths, and their energies are too uncertain for small differences to be trusted.

The task is to build a method that predicts major fragments and their relative intensities from computed pathways, with accuracy stated on molecules whose measured spectra were held out.

## Why it matters

Metabolomics and drug-metabolism groups would use it on day one to explain unexpected peaks in tandem spectra and to predict fragments for molecules without library entries.

## The benchmark

Status: **needed**.

Reference data are measured tandem spectra from public libraries and the published literature, plus barrier heights from high-level reference calculations for a subset of pathways. The benchmark keepers hold out molecules not used in tuning. The harness reports fragment recall and intensity error on the stated CPU node.

## What exists today

Rule-based and learned predictors for tandem spectra are used in practice and are fast. Physics-based pathway methods are explored in research work, but they are slow, and their energy errors often matter more than the approximations used to search. No open tool combines these steps and is tested on a broad held-out set.

## Where to start

Begin with a small protonated molecule whose tandem spectrum is well measured. Enumerate candidate breakup paths with a simple bond-breaking rule set, then compute energies with a fast method. Compare the predicted major fragments with measurements. Calibrate the energy ranking with a few high-level barriers. Add more molecule families only after the first one meets its target.

## What counts

Meets the target if the fragment recall and intensity lines both hold on held-out molecules on the stated node. Partial credit goes to a method that predicts the major fragment for most molecules in one class, stated with its limits.
