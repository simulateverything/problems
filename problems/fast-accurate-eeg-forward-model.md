---
id: fast-accurate-eeg-forward-model
title: Fast, accurate EEG forward model on realistic heads
short: A fast calculation of the electrical signal that brain activity produces at the scalp, accurate enough to replace slow solvers in EEG studies.
field: neuroscience
tags:
- eeg
- forward model
- head model
- boundary element
- source localisation
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Source analysis of EEG could run on every participant's own head model within minutes, rather than over hours.
target:
- metric: Scalp potential error against a converged finite element reference on the same head mesh and dipole sources, mean relative error over held-out dipole positions
  goal: ≤ 1%
- metric: Wall time to compute the lead-field matrix for a 1-million-element head mesh and 2,000 source locations, one H100 GPU
  goal: ≤ 30 s
- metric: Wall time for the same task, one 16-core CPU workstation
  goal: ≤ 10 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few GPU-weeks for development. Each benchmark run takes seconds to minutes on one H100.
starting_points:
- name: MNE-Python
  url: https://github.com/mne-tools/mne-python
  note: A common EEG analysis toolkit, and the standard place where forward models are used.
- name: OpenMEEG
  url: https://github.com/openmeeg/openmeeg
  note: An open boundary element solver for EEG and MEG forward models, the main baseline.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

EEG records very small voltages on the scalp. To find where in the brain they come from, scientists compute what each possible source would produce at each electrode. That calculation depends on the shape and electrical conductivity of the head, and it is done with numerical solvers on a mesh built from an MRI scan.

Accurate solvers are slow on fine meshes, so many studies use coarse meshes or simple spheres, which loses accuracy. The problem is to write a solver that gives the same answers as a high-accuracy reference on realistic heads, and is fast enough to run for each participant.

A good result is a validated code that anyone can build from source, with a stated error on realistic meshes.

## Why it matters

EEG researchers and clinical groups run source analysis on each participant. A researcher preparing a study would use the tool on day one to build the forward model for every participant's head, and check it against the reference on a few cases.

## The benchmark

Status: **needed**.

The reference is a converged finite element solution on a set of realistic head meshes, with conductivity values taken from the literature. The held-out part is head meshes and conductivity settings not in the development set, plus dipole sources at positions the developer does not see until the code is frozen. The harness computes relative scalp error per dipole and the wall time on the stated hardware.

## What exists today

Boundary element tools such as OpenMEEG, and finite element pipelines used with MNE-based workflows, compute these forward models in widely used open software. Accuracy is good on standard meshes, but run times grow quickly with mesh size, and finite element runs on fine meshes can take hours. Fast and accurate together is the gap, and the figures vary with the mesh and solver settings.

## Where to start

Start by reproducing OpenMEEG results on a standard head mesh, then profile where the time goes. Try a fast multipole method, which speeds up the summation over the boundary, and test first on a sphere, where the exact answer is known. Port the dense step to CUDA. Check each mesh size against the converged reference before measuring its speed.

## What counts

Meets the target if the error and both speed lines pass on held-out meshes, and the licence line passes. Partial results earn credit for error and speed on one mesh type, or for an exact sphere solution with a stated speed.
