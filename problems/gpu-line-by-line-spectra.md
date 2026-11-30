---
id: gpu-line-by-line-spectra
title: Fast line-by-line gas absorption spectra on a GPU
short: A fast code that works out the absorption of light by each sharp line of gases such as water vapour and carbon dioxide, at many wavelengths.
field: climate
tags:
- line-by-line
- spectroscopy
- gpu
- absorption
- hitran
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Radiation codes could be checked against a line-by-line reference across many atmospheric profiles, which is now too slow to do routinely.
target:
- metric: Absorption coefficients across a spectral range, against an established line-by-line code on hidden conditions (relative error)
  goal: ≤ 0.1 %
- metric: Wall time for a 1 cm⁻¹ resolution spectrum over 10⁴ levels, one H100 GPU
  goal: ≤ 1 min
- metric: Agreement of the total absorption between two runs with the same inputs (pass or fail)
  goal: Pass
compute: A few GPU-weeks of engineering. Tests take minutes on one GPU.
starting_points:
- name: HITRAN
  url: https://hitran.org
  note: The line database used by line-by-line codes, which is the input to this problem.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Gases in the atmosphere absorb light at very specific wavelengths, where the molecules vibrate or rotate. Each absorption line has a shape set by temperature and pressure. Adding up millions of these lines for each layer and wavelength is the basic calculation behind every radiation code.

Line-by-line codes do this sum directly. They are the reference for fast radiation codes, but they are slow. A single spectrum over a range of layers can take a long time on a CPU, so checks are run only on a few profiles.

This problem asks for a line-by-line code that runs on a graphics card. It should match an established code on hidden conditions and produce a full spectrum over many layers in about a minute.

## Why it matters

Radiation developers and spectroscopists would use it on day one to test fast codes across many profiles. It would make routine checks possible on each change to a radiation scheme.

## The benchmark

Status: **needed**.

The reference is an established line-by-line code run on a set of atmospheric conditions and spectral ranges, using line data from the standard database. The benchmark keepers hold back a hidden set of conditions, generated after the GPU code is frozen. The harness reports the absorption error on the hidden conditions, the run-to-run agreement and the wall time for one spectrum on one H100 GPU.

## What exists today

Established line-by-line codes are used as references in radiation research. They run on CPUs and are slow on large spectral ranges. GPU versions have been written for specific tasks, but few are open and complete. Fast radiation codes are tested against line-by-line results only on a few profiles.

## Where to start

Start with a single gas and a single line shape, and check the absorption against the reference codes. Add the line sum and the continuum separately. Use a fixed line cutoff and check its effect on the total. Split the work across layers and wavelengths so that each thread does a similar amount of work.

## What counts

Meets the target if all three lines pass on the hidden conditions. Partial credit for a code that matches the reference for a single gas, or one that is accurate but misses the time goal by up to ten times.
