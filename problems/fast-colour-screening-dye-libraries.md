---
id: fast-colour-screening-dye-libraries
title: Fast colour screening for large libraries of dye molecules
short: Quickly estimates the colour of many candidate dye molecules at once, so that only the most promising ones go to slower calculations.
field: chemistry
tags:
- dyes
- screening
- semi-empirical
- absorption
- high-throughput
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: A dye designer could sort a library of tens of thousands of molecules by colour overnight, then check the top few hundred more carefully.
target:
- metric: Mean absolute error of vertical absorption energies vs TDDFT on a held-out set of organic dyes
  goal: ≤ 0.3 eV
- metric: Spearman rank correlation with measured absorption maxima for held-out dyes
  goal: ≥ 0.7
- metric: Time to screen 10,000 molecules of up to 50 atoms, one 64-core CPU node
  goal: ≤ 12 hours
compute: Screening needs one fast calculation per molecule, so a library of this size fits in a night on a CPU node. Building the parameter set needs a reference set of excitation energies.
starting_points:
- name: xtb
  url: https://github.com/grimme-lab/xtb
  note: Widely used open semi-empirical code, a sensible base for a fast excited-state screen.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A dye designer may have a library of tens of thousands of candidate molecules and no way to measure them all. Standard TDDFT gives reliable colours, but each molecule can take hours, which is too slow for a library of this size.

Semi-empirical methods are much faster. They use simplified physics and fitted parameters, so their errors are larger, and they can fail for unusual chemistry such as metal-containing dyes.

The task is to build a screening method whose errors are small enough that it gives the right order of colours, so that a shortlist from the screen contains the best candidates.

## Why it matters

A dye or pigment company would run the screen on day one to sort a virtual library by colour. The aim is to shrink the list that goes to synthesis or to slower calculations, which saves both time and material.

## The benchmark

Status: **needed**.

Reference data are TDDFT excitation energies for organic dyes, plus measured absorption maxima from public spectral databases. The benchmark holds out a set of dyes with scaffolds that do not appear in the training set. Ranking is checked against measured values. Speed is measured on the stated CPU node with a library of 10,000 molecules.

## What exists today

Semi-empirical excited-state models are fast, and some are available in open codes. Their errors are often several tenths of an eV, and they can be poor for unusual chemistry. Screening pipelines usually fall back on TDDFT for the final shortlist, which is much slower.

## Where to start

Choose a semi-empirical method with an open code and an excited-state option. Test it on a small set of dyes against measured maxima. Find where it fails, for example with charge-transfer dyes or metal-containing ones, and add a simple correction for each class. Use a library with many scaffolds, not one family. Remember that a good screen needs the right order more than the right absolute numbers.

## What counts

Meets the target if the error, ranking and speed lines all hold on the held-out library. Partial credit goes to a screen that gets the ranking right for at least one class of dyes, stated with its limits.
