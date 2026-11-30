---
id: gpu-gaussian-initial-conditions
title: A GPU generator for Gaussian initial conditions
short: A fast tool that builds the random starting density field of a simulation on a graphics card, with the same seeds giving the same result on any machine.
field: cosmology
tags:
- initial-conditions
- gpu
- gaussian-random-field
- fft
- reproducibility
difficulty: 26
benchmark: needed
status: open
reviewed: false
unlocks: Large sets of starting states could be built in minutes, so researchers could test many seeds and cosmologies quickly.
target:
- metric: Power spectrum of the generated field vs the input spectrum, k below the Nyquist scale, measured on one H100 GPU
  goal: ≤ 0.5% error
- metric: Time to build initial conditions for 4096³ grid points, one H100 GPU
  goal: ≤ 60 s
- metric: Bit-level match of the output across two different GPU models for the same seed
  goal: 'pass/fail: identical or within 10⁻⁷ relative'
compute: One GPU for the main tests. Reference fields are cheap to build on a CPU.
starting_points:
- name: nbodykit
  url: https://github.com/bccp/nbodykit
  note: Python toolkit with tools for building and measuring Gaussian random fields.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A simulation starts from a random density field with a set statistical pattern, usually defined by a power spectrum. Building the field needs a three-dimensional Fourier transform on a large grid. For very large grids, memory and transform time dominate. A small change in the arithmetic order can also change the output, which makes results hard to reproduce between machines.

Running the field build on a GPU is fast, but GPUs differ in how they sum numbers, and random number generators must be split across threads without overlap. Both issues affect reproducibility, and both must be handled before large suites of seeds can be trusted.

The ask: a GPU tool that builds Gaussian initial conditions fast, reproduces the input spectrum, and gives the same result for the same seed across GPU models.

## Why it matters

Simulation groups building large suites of boxes need fast, repeatable starting states. On day one, a team would create a thousand seeds for a covariance study and be sure each one can be rebuilt later.

## The benchmark

Status: **needed**.

The reference is a CPU build of the same field with the same seed, using a validated library. Test seeds are chosen after the tool is frozen. The harness measures the output power spectrum against the input, the build time for 4096³ grid points on one H100 GPU, and the match across two GPU models.

## What exists today

Several libraries build Gaussian fields on CPUs, and GPU versions exist within some cosmology codes. Reproducibility across GPU models is often not documented, and users usually rebuild fields on the same hardware. Build times for the largest grids are reported for a few systems only, and the tools are not always packaged for general use.

## Where to start

Begin with a CPU reference build and check the spectrum for a range of grid sizes. Port the Fourier transform and the random number generator to the GPU, using a counter-based generator so each grid point gets its own numbers. Test the output for each seed against the CPU build, and check the match across two GPU models. Then measure the time on the largest grid that fits in memory.

## What counts

A solution meets the target when all three lines are met on the stated hardware. Partial credit goes to a GPU build that meets the spectrum and time lines but not the cross-model match, or a CPU build that meets the match line.
