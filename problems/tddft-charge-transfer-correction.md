---
id: tddft-charge-transfer-correction
title: A learned correction for TDDFT errors on charge-transfer excitations
short: Makes a common cheap method give reliable colour-change energies for molecules where charge moves a long way across them.
field: chemistry
tags:
- excited-states
- tddft
- charge-transfer
- density-functional
- correction
difficulty: 38
benchmark: needed
status: open
reviewed: false
unlocks: Chemists could trust cheap calculations of light absorption for dyes, solar-cell materials and photoswitches, instead of checking each one with slower methods.
target:
- metric: Mean absolute error of vertical excitation energies for charge-transfer states vs high-level multireference references, held-out molecules
  goal: ≤ 0.2 eV
- metric: Cost of the correction plus the TDDFT run for a 100-atom molecule, one 32-core CPU node, relative to the uncorrected TDDFT run
  goal: ≤ 1.2× the uncorrected run time
- metric: 'Pass/fail: correction is applied as a post-processing step to the output of an unmodified TDDFT code'
  goal: 'Yes'
compute: Training needs a few thousand high-level excitation energies and a GPU for a few days. Applying the correction to one molecule takes about as long as the TDDFT run it corrects.
starting_points:
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open-source Python code with TDDFT and wavefunction methods, a practical base for generating outputs to learn from.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Time-dependent density functional theory, or TDDFT, is the workhorse for predicting which colours a molecule absorbs. It is cheap enough for hundreds of atoms. It also has a known blind spot. When an electron moves a long way across a molecule, as in many dyes and solar-cell materials, TDDFT often puts the absorption energy too low by a large margin.

The fix is not obvious. Better functionals help only in part, and the accurate methods that avoid the error cost far more. The problem is to build a correction that catches this error for charge-transfer states, using only quantities a TDDFT code already produces.

The task is to deliver a correction model, with its training data and code, that takes a standard TDDFT result and returns excitation energies within a stated error on molecules it was not trained on.

## Why it matters

Photochemists, dye designers and materials scientists screen many candidate molecules every week. On day one they would run the corrected method on a library of candidates and keep only those whose colour matches the design brief. They would not pay for expensive reference calculations on each one.

## The benchmark

Status: **needed**.

Reference data come from high-level multireference calculations on a set of charge-transfer molecules, plus measured absorption maxima from published spectra where they exist. Part of the set is held out. The benchmark keepers hold out molecules the model never sees during training. The harness reports error on that held-out set and run time on the reference hardware.

## What exists today

Standard TDDFT with common functionals is fast and widely used, but its charge-transfer errors are known to be large and to depend on the molecule. Range-separated hybrid functionals reduce the error for many cases. They do not remove it for all of them, and the choice of functional still has to be made by hand for each class of molecule. Wavefunction methods are accurate but scale much worse with molecule size.

## Where to start

Begin with charge-transfer molecules where high-level references already exist in the literature or can be generated with an existing multireference code. Use TDDFT outputs from several functionals as inputs. Test simple corrections first, such as a term based on the spatial overlap between occupied and virtual orbitals, before trying neural networks. Keep a clean split between training and held-out molecules from the start. Report error as a function of charge-transfer distance so that failures stay visible.

## What counts

Meets the target if the held-out error is at or below 0.2 eV on charge-transfer states and the run-time line holds. Partial credit goes to a correction that cuts the error by at least half on the same set, even if it misses 0.2 eV.
