---
id: reliable-ground-state-for-correlated-oxides
title: Reliable ground-state method for strongly correlated bulk oxides
short: A method for the electron state of bulk oxides where the standard calculation fails, giving the right insulator, magnetic order and gap for compounds held back from testing.
field: materials
tags:
- strongly-correlated
- oxides
- ground-state
- electronic-structure
- magnetism
difficulty: 88
benchmark: needed
status: open
reviewed: false
unlocks: Oxide researchers could predict whether a new compound is an insulator, a metal or a magnet, and its gap, before a sample is grown.
target:
- metric: Band gaps of 40 held-out correlated oxides against measured gaps
  goal: Mean absolute error ≤ 0.2 eV
- metric: Insulating or metallic state of held-out oxides against measured transport data
  goal: Correct in ≥ 90 % of cases
- metric: Wall time for a 40-atom cell, one H100 GPU
  goal: ≤ 48 hours
compute: A GPU cluster for each compound. Strongly correlated states need beyond-standard methods with large cells, so runs are costly and need careful checks.
starting_points:
- name: TRIQS
  url: https://triqs.github.io/triqs
  note: An open toolkit for many-body calculations, a reference for the correlated methods that such a solver builds on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Some oxides and related compounds are insulators or magnets that standard density functional calculations get wrong. The electrons on certain atoms are strongly correlated, and the standard approximations spread them out too much, so a metal is predicted where the real material is an insulator. Corrections such as the Hubbard term help, but their value must be chosen for each compound, and the answer can depend on that choice.

The result matters for batteries, catalysts and spintronic devices, where the state of the oxide sets the function. A method that gives the right state without a fitted parameter for each compound would be a large step.

The ask is a ground-state method for bulk correlated oxides, that predicts the insulating state, the magnetic order and the gap for compounds held back from testing, with a cost that a group could afford.

## Why it matters

Researchers who design oxide catalysts, battery cathodes and spintronic materials would use it on day one. They would enter a new oxide, get its state and gap, and decide whether it is worth growing or testing.

## The benchmark

Status: **needed**.

Reference data are measured band gaps and transport results from published studies of correlated oxides, and the magnetic order from neutron diffraction where available. The benchmark keepers hold back 40 oxides with their measurements, which are not released. The harness reports the gap error, the state accuracy on the held-out set, and the wall time on one H100 GPU for a 40-atom cell.

## What exists today

Hubbard-corrected density functional calculations are standard for these oxides, and their results agree with measurements for many compounds when the correction is chosen with care. Hybrid functionals and beyond-standard methods do better for some cases, but at higher cost. No open method is known to me that is tested on a large held-out set of oxides with no fitted parameter for each compound.

## Where to start

Begin with a well-known correlated oxide where the Hubbard-corrected calculation works, and check the gap and the magnetic order against measurements. Then test the method on a set of compounds where the standard approach fails, and record the cases where the answer depends on the chosen parameter. Use a parameter-free route for the held-out set, and report the failures by compound family.

## What counts

Meeting the target needs the gap error, the state accuracy and the wall time together. Partial results are a method that gets the state right for one family of oxides without a fitted parameter, and a gap test on a small held-out set.
