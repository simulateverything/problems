---
id: ternary-oxide-composition-space-search
title: Global crystal search across the composition space of ternary oxides
short: One automated search that covers many ternary oxide compositions and their structures, so new oxide compounds are not missed by hand-picked choices.
field: materials
tags:
- oxides
- ternary
- composition-space
- crystal-structure-prediction
- high-throughput
difficulty: 88
benchmark: needed
status: open
reviewed: false
unlocks: A full map of stable ternary oxides could be produced by computer, showing which unknown compounds are worth making and which are not stable at all.
target:
- metric: Share of known stable ternary oxides in a held-out set of 100 compounds that the scan reproduces as stable within 25 meV per atom of the hull, against the reference DFT convex hull
  goal: ≥ 85 %
- metric: 'False positives: share of compositions predicted stable that the reference DFT hull marks as unstable by more than 25 meV per atom, same set'
  goal: ≤ 10 %
- metric: Wall time to scan one ternary chemical system with up to 40 atoms per cell, one H100 GPU for energy evaluation and one 64-core node for control
  goal: ≤ 24 h
compute: Very large in total, because it needs thousands of structure relaxations per system across many systems. A cheap learned energy model is essential, and DFT is used only to check the shortlist.
starting_points:
- name: Materials Project
  url: https://materialsproject.org
  note: A public source of known ternary oxides and DFT convex hulls for the reference and the training data.
- name: pymatgen
  url: https://github.com/materialsproject/pymatgen
  note: Provides phase diagram and convex hull tools for scoring stability.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

There are many possible ternary oxides, combining three elements with oxygen in many ratios. Most have never been made or studied. A chemist can test only a few by hand, and existing databases cover only part of the space. Stable compounds can be missed simply because nobody chose them to search.

This problem asks for a search that covers many ternary oxide compositions and structures, and predicts which are stable against decomposition into other compounds. The stability is measured against the convex hull, the set of lowest energies over all compositions. The scan should be scored on a held-out set of known oxides and on predicted compositions that a reference calculation marks as unstable.

The difficulty is the scale. The search must be cheap enough to cover many chemical systems, and accurate enough that the stable-or-not call is right near the hull.

## Why it matters

Teams searching for new oxides for batteries, catalysts or electronics need to know which compositions are worth making. On day one they would run the scan for a chemical system of interest and take the predicted stable compositions to a synthesis or a finer study.

## The benchmark

Status: **needed**.

The reference is a DFT convex hull for each system in a held-out set of 100 known ternary oxides, computed with one functional and settings fixed in advance. The scan is scored on whether it predicts stability within 25 meV per atom of that hull. The held-out set is kept by the benchmark keepers and revealed after the method is frozen, and a second set of new compositions is labelled by DFT after the code is frozen. Reference hardware is one H100 GPU and one 64-core CPU node.

## What exists today

Large high-throughput databases of computed oxide stability exist, and machine-learned potentials are increasingly used to screen compositions. Coverage and accuracy vary by system, and most published scans are not tested on a fresh set of compositions labelled after the code is frozen. A scan that covers ternary oxides with a shared, hidden benchmark for stability is not yet established.

## Where to start

Begin with one ternary system that has many known compounds. Compare the scan's predicted hull with the reference hull for known compositions, and measure the error. Add a cheap learned energy model and check its hull against DFT on a few new compositions. Extend to more systems, and track false positives separately. Keep the held-out set aside until the scan is frozen, and log every decision on a composition so that the results can be reproduced.

## What counts

A solution meets the target if the stability hit rate and false-positive rate hold on the held-out and fresh sets within the time limit. Partial credit goes to a scan that meets the hit-rate goal for one chemical system family, such as lithium or sodium oxides.
