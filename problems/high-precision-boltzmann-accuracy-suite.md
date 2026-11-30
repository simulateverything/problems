---
id: high-precision-boltzmann-accuracy-suite
title: A shared accuracy suite for CMB Boltzmann codes
short: A common set of test models and reference outputs that shows how far each CMB code is from a high-precision answer.
field: cosmology
tags:
- boltzmann
- accuracy
- benchmark
- cmb
- testing
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Code authors and survey teams could state, for each code and setting, how far its answer is from the reference, and pick settings with confidence.
target:
- metric: Max relative difference in C_ℓ^TT for ℓ ≤ 2500 between the suite reference spectra and a second independent solver at the same settings, 50 ΛCDM and extension models
  goal: ≤ 0.05%
- metric: Wall time to generate the reference spectra for 50 models, one 64-core CPU node
  goal: ≤ 24 h
- metric: Per-model error table for a blind set of 200 models, listing each tested code's worst error in C_ℓ^TT, published with the suite
  goal: All 200 rows present
compute: CPU only. Needs two independent Boltzmann codes and a few thousand CPU-hours for the reference set.
starting_points:
- name: CLASS
  url: https://github.com/lesgourg/class_public
  note: One of the two reference codes the suite would compare.
- name: CAMB
  url: https://github.com/cmbant/CAMB
  note: The second independent code for cross-checking.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A Boltzmann code is only as useful as its known accuracy. Two respected codes can give answers that differ by more than the precision of the data, and the difference depends on the settings. Users often pick default settings without knowing how far those are from the truth.

There is no exact solution for the full calculation, so accuracy has to be judged against a reference that is run harder or built independently. Such a reference needs many models, tight tolerances, and checks that two different codes agree. Without a shared set of test models, each team builds its own, and results cannot be compared.

The problem asks for a public suite: a fixed set of models, reference spectra with a stated accuracy, and a method for showing per-model error for each code and setting. The suite must include a blind set that the code authors do not see before they report results.

## Why it matters

Developers of Boltzmann codes and survey teams that choose their settings would use it on day one. Developers would see where their default settings fail, and survey teams would know which settings are safe for their precision.

## The benchmark

Status: **needed**.

Reference spectra are produced by two independent solvers at tight settings, for ΛCDM and a few standard extensions drawn before freezing. The blind set of 200 models is chosen by the benchmark keepers after freezing, and its reference values are kept private until the results are scored. The harness reports the maximum error in C_ℓ^TT over ℓ ≤ 2500 for each code and setting. Reference generation time is measured on one 64-core CPU node.

## What exists today

CLASS and CAMB have been compared against each other in the literature, and both are used for careful work. Their default settings are known to differ in some regimes. No shared, public suite that scores each code and setting on a blind set is in common use. Reference runs are usually made ad hoc, which makes results hard to compare across papers.

## Where to start

Start by choosing 50 models that span ΛCDM and two standard extensions, and produce reference spectra with both CLASS and CAMB at the tightest settings. Where they disagree, find which setting causes the difference. Write a harness that takes any code's output and returns the per-model error table. Then fix a blind set of 200 models with a private reference and publish the table format.

## What counts

Meets the target if the reference agreement, generation time and per-model table all pass. Partial credit for the reference set and error table on ΛCDM alone, without the blind set.
