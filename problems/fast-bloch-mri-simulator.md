---
id: fast-bloch-mri-simulator
title: Fast MRI simulator checked against exact signal physics
short: A fast simulator of the signal an MRI scanner measures from tissue, accurate enough to test image reconstruction.
field: medicine
tags:
- mri
- bloch equations
- simulation
- imaging
- signal
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Imaging scientists could test new fast-scan designs and reconstruction methods on simulated data with known answers, before any volunteer is scanned.
target:
- metric: Signal magnitude error vs exact Bloch integration over 1,000 random sequence and tissue cases, mean relative error
  goal: ≤ 1%
- metric: Signal phase error vs exact Bloch integration over the same cases, mean absolute error
  goal: ≤ 0.02 rad
- metric: Wall time for one 3D fast spin-echo sequence on a 256 × 256 × 256 grid, one H100 GPU
  goal: ≤ 60 s
compute: Weeks of engineering on a laptop or GPU workstation. Testing needs one H100 GPU for the timing lines.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An MRI scanner builds images from the signal of hydrogen nuclei as they tip and relax in a magnetic field. The signal depends on the tissue's relaxation times, on the timing of radio pulses and gradients, and on the field itself. Researchers design new scan sequences and reconstruction methods, and they need to know what the signal will look like before testing on people.

The Bloch equations describe this behaviour for each small packet of spins in a voxel. Solving them exactly, step by step, is accurate but slow for a full three-dimensional sequence. Faster approximations exist, and they trade accuracy for speed in ways that depend on the sequence.

The problem is to build a simulator that matches exact integration within a small error on random sequences and tissues, and that runs a full 3D sequence in about a minute on one GPU.

## Why it matters

Imaging scientists designing faster MRI scans would use the simulator to test sequences and reconstruction algorithms on data with a known correct answer. This happens before any scan on a volunteer, which saves time and scanner access.

## The benchmark

Status: **needed**.

Reference data are exact Bloch solutions, computed by matrix exponentials for each piecewise-constant pulse interval, on random sequences and random tissue relaxation parameters inside published ranges. Benchmark keepers hold out a set of sequences and parameter ranges, generated after the code is frozen, and score them once. The harness reports signal magnitude and phase errors against the reference, and times one 3D sequence on the stated GPU.

## What exists today

Exact or fine-step Bloch simulators are standard and trusted, but they are slow for full 3D sequences. Faster approximations, such as the extended phase graph method, are used in practice and their accuracy depends on the sequence. Open GPU simulators that are validated against exact integration across many random sequences are not common.

## Where to start

Implement exact Bloch integration for one spin packet using matrix exponentials, and use it as the reference. Then implement a fast approximation, such as an extended phase graph for spin-echo sequences, and measure where it fails. Build a GPU kernel that processes many voxels at once. Validate on random sequences before using real sequence files.

## What counts

Meeting the magnitude and phase lines and the GPU time line is a full win. Partial credit for accurate results on spin-echo sequences only, or for the accuracy lines on a laptop CPU within ten minutes per sequence.
