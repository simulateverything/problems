---
id: displacement-damage-cascade-surrogate
title: A surrogate for displacement damage in materials under neutron exposure
short: A learned model that predicts how many atoms in a metal are knocked out of place by neutrons, for ageing studies of reactor materials.
field: nuclear
tags:
- displacement-damage
- surrogate
- materials
- neutron-irradiation
- radiation-damage
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Materials teams could estimate radiation damage for many alloys and neutron spectra at once, and screen materials before costly irradiation tests.
target:
- metric: Displacements per atom vs full cascade simulations on 300 blind neutron energy spectra and materials, mean relative error
  goal: ≤ 10 %
- metric: Surviving defect count after cascade recombination vs full simulation for the same cases, mean relative error
  goal: ≤ 15 %
- metric: Evaluation time for 10⁴ material and spectrum combinations, one 8-core laptop CPU
  goal: ≤ 30 s
- metric: 'Uncertainty: fraction of blind cases inside the emitted 90 % interval'
  goal: ≥ 85 % and ≤ 95 %
compute: Training on a few thousand molecular dynamics cascade simulations, each on a GPU for minutes to hours. Evaluation runs on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a fast neutron hits a metal atom, the atom can knock others out of place, and the knocked atoms can knock more. The resulting cascade leaves vacancies and interstitial atoms behind. The number of displaced atoms per atom of material, called dpa, is the standard measure of damage in reactor materials. Full cascade simulations are accurate but costly, so most dpa values are computed with simple formulas. The ask is an open surrogate that predicts dpa and surviving defect counts from the material and the neutron spectrum, trained on cascade simulations, and tested on blind cases with honest intervals.

## Why it matters

Materials engineers use dpa to rank steels and alloys for reactor service. On day one, an engineer computes dpa for a candidate alloy in a given neutron spectrum and compares it with a planned irradiation.

## The benchmark

Status: **needed**.

Reference values come from full molecular dynamics cascade simulations for a set of metals and neutron energy spectra. Three hundred material and spectrum combinations form a blind, held-out set kept by benchmark keepers, and the author does not see their cascade results. The harness compares dpa and surviving defect counts on that set, checks interval coverage, and times 10⁴ evaluations on an 8-core laptop CPU.

## What exists today

The standard dpa formula is used in practice, and it is quick. It does not capture cascade recombination well, and its results depend on the displacement energy chosen for each material. Surrogates for defect production exist in research papers, and few are open and tested on blind cases.

## Where to start

Run cascade simulations for one pure metal at a few primary knock-on energies, and record the number of displaced and surviving defects. Fit a simple model in energy, and test on held-out energies. Add a second metal, and then a spectrum-weighted average. Calibrate intervals with an ensemble.

## What counts

Meeting the target means passing all four lines on the blind cases. Partial credit goes to a surrogate that matches the displacement counts within 15 % for one pure metal over its energy range.
