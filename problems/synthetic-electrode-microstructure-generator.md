---
id: synthetic-electrode-microstructure-generator
title: Generator of synthetic battery electrode microstructures
short: A tool that creates realistic virtual 3D electrode structures, so that simulations can run without a new microscope scan.
field: energy
tags:
- microstructure
- synthetic data
- battery electrodes
- tomography
- statistics
difficulty: 46
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could generate large sets of realistic virtual electrodes for transport studies, without waiting for scans of each new recipe.
target:
- metric: Two-point correlation function and tortuosity of generated electrodes, compared with held-out tomography scans; mean error in tortuosity
  goal: ≤ 3%
- metric: Fraction of generated structures that pass a particle-overlap and connectivity check
  goal: ≥ 99%
- metric: Generation time for one 512³-voxel volume, one NVIDIA H100 GPU
  goal: ≤ 30 s
compute: A few GPU-weeks to build and tune the generator and to compute statistics on held-out scans. Each generated volume needs a few gigabytes of memory.
starting_points:
- name: ITK
  url: https://itk.org
  note: Open toolkit for handling 3D image volumes and measuring their statistics.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Electrode microstructures are hard to get in quantity. A three-dimensional scan takes time and a specialized instrument, and each new recipe needs its own. Simulation studies often need many structures with controlled variations, which scans cannot easily give. A generator that produces realistic virtual electrodes would fill that gap, provided that the virtual structures match the real ones in the features that matter for transport.

The problem is to write a generator that takes a small set of statistical descriptors, such as the particle size distribution, the porosity and the spatial correlation of solid and pore, and produces three-dimensional volumes that match the scans in those descriptors. Generated volumes must not contain overlapping particles, and they must remain connected where real electrodes are.

A working tool would let researchers study how microstructure controls performance without needing a scan for every case.

## Why it matters

Battery modelers need many realistic structures to test transport codes and surrogate models. On day one, a modeler would generate a set of virtual electrodes with a chosen porosity and particle size, run a transport solver on each, and compare the trends with those seen in measured electrodes.

## The benchmark

Status: **needed**.

Reference statistics come from tomography scans of battery electrodes, segmented with a fixed documented threshold. The benchmark keepers hold out a set of scans that are not used to tune the generator. The harness compares two-point correlation functions and tortuosity between generated volumes and these held-out scans, checks overlap and connectivity on every generated volume, and measures generation time on one H100 GPU.

## What exists today

Random sphere packings and Gaussian random field methods are widely used to create virtual porous media. They are fast, but they often miss the particle contacts and size spread of real electrodes. Methods that match correlation functions exist in other porous-media fields, and their use for battery electrodes is less developed. Published checks against held-out scans are limited.

## Where to start

Begin with a sequential packing method that places spheres with a size distribution and rejects any overlap. Then match a few-point correlation function by adjusting the packing rule. Compare tortuosity with the scans, and fix the features that differ most. Keep the generator simple, and write down every parameter so that others can reproduce each generated set.

## What counts

A submission meets the target if all three lines are met on the held-out scans. Partial credit goes to a generator that matches the correlation line but not the tortuosity line, and to a documented open generator that others can run on new particle size data.
