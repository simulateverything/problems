---
id: gpu-eddy-resolving-ocean-port
title: A GPU port of an eddy-resolving ocean model
short: A faster version of an ocean model that resolves eddies a few kilometres across, so that regional studies can run for decades on one graphics card.
field: climate
tags:
- ocean model
- eddy-resolving
- gpu
- ocean circulation
- port
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Eddy-resolving ocean studies could run for decades at a time, which is now a multi-month job for most groups.
target:
- metric: Sea surface height and temperature fields after 5 simulated years in a regional test, against the original CPU model (relative error)
  goal: ≤ 0.5 %
- metric: Wall time for 5 simulated years of a 1/12 degree regional domain, one H100 GPU
  goal: ≤ 3 days
- metric: Conservation of heat and salt in the domain over 5 years (relative drift)
  goal: ≤ 10⁻⁸ per year
compute: A few GPU-months of engineering. Each validation run takes days on one GPU.
starting_points:
- name: NEMO
  url: https://www.nemo-ocean.eu
  note: A widely used ocean model with a regional configuration, a good reference for the port.
- name: MOM6
  url: https://github.com/NOAA-GFDL/MOM6
  note: Another open ocean model, for comparison of the numerical methods.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Eddy-resolving ocean models use grid cells a few kilometres across, so they can see the eddies that carry heat and carbon. They are much better than coarse models for the ocean's transport. They are also very costly, and a decade-long run on a large cluster can take months.

Ocean models were written for CPU clusters, with code that moves data between many routines. Porting them to graphics cards is a large job. A naive port can run slower than the original or give answers that drift from the reference over long runs.

This problem asks for a faithful GPU port of an eddy-resolving ocean model. It should match the original on a regional test, conserve heat and salt, and run five simulated years in days on one graphics card.

## Why it matters

Physical oceanographers and regional ocean forecasters would use it on day one to run long eddy-resolving experiments. They could test how eddies change the ocean's heat and carbon transport over decades.

## The benchmark

Status: **needed**.

The reference is the original CPU ocean model run on a regional test domain with fixed forcing and open boundaries. A hidden 5-year case, generated after the port is frozen, is held back by the benchmark keepers. The harness compares sea surface height and temperature with the reference, checks heat and salt conservation and times the 5-year case on one H100 GPU.

## What exists today

Original ocean models run on CPU clusters, and some have GPU ports for parts of the code. Complete open GPU ports of eddy-resolving models are not common. Long eddy-resolving runs remain costly, which limits how many configurations and sensitivity tests are carried out.

## Where to start

Profile the original model and find the top routines by time, which are usually the tracer advection and the vertical mixing. Port the tracer advection first and check it against the CPU result for one month. Keep the vertical mixing solver on the GPU to avoid transfers. Use a fixed reduction order for sums so that CPU and GPU agree.

## What counts

Meets the target if all three lines pass on the hidden case. Partial credit for a port that matches the original for one simulated year and conserves heat and salt, or one that is accurate but misses the time goal by up to three times.
