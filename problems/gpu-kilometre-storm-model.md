---
id: gpu-kilometre-storm-model
title: A GPU port of a kilometre-scale storm model
short: A faster version of a model that resolves individual thunderstorms, so that it can run for a whole season on a single graphics card.
field: climate
tags:
- convection-permitting
- gpu
- nonhydrostatic
- storms
- weather model
difficulty: 33
benchmark: needed
status: open
reviewed: false
unlocks: Regional studies of storms could run at full resolution over a whole season, not only in short cases.
target:
- metric: Surface rainfall and updraft statistics for a 40-day regional case, against the original CPU model (relative error)
  goal: ≤ 2 %
- metric: Wall time for a 40-day regional case at 1 km grid spacing, one H100 GPU
  goal: ≤ 3 days
- metric: Bit-level reproducibility across two runs with the same inputs (pass or fail)
  goal: Pass
compute: A few GPU-months of engineering. Each validation run takes hours to days on one GPU.
starting_points:
- name: WRF
  url: https://github.com/wrf-model/WRF
  note: A widely used regional model with well-documented storm physics, to use as the reference.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A kilometre-scale model can see individual thunderstorms. It is better than a coarse model at placing rain and at showing how storms organise, but it is far more costly. A single season over a large region can take weeks on a large CPU cluster.

Most regional models were written for CPU clusters. Their code is spread across many routines that move data between memory and processors in ways that graphics cards do not handle well. Porting the code is a large job, and a naive port can be slow or give slightly different answers.

This problem asks for a faithful GPU port of a kilometre-scale storm model. It should match the original model's rainfall and updraft statistics, and run a season-long regional case in days on one graphics card.

## Why it matters

Regional climate and weather scientists would use it on day one to run storm-resolving experiments for whole seasons. Better statistics on storms would support studies of extreme rain and flood risk.

## The benchmark

Status: **needed**.

The reference is the original CPU model run on a set of regional cases with fixed forcing and initial conditions. Two cases are kept back: a hidden 40-day case generated after the port is frozen, and a different season. The harness compares the rainfall and updraft statistics against the reference and times the 40-day case on one H100 GPU. It also checks that two runs with the same inputs give identical output.

## What exists today

The original models run on CPU clusters and some have GPU ports for parts of the code. Full GPU versions of kilometre-scale regional models are not common in open form. Such models are used in research and forecasting, but their long-run cost limits how many seasons are tested.

## Where to start

Profile the original model and find the top five routines by time. Port the dynamics first, since it is simplest, and check it against the CPU output for a short case. Then port the microphysics and radiation. Keep the data layout fixed and avoid copies between host and device during each time step. Use a reproducible reduction order for sums.

## What counts

Meets the target if all three lines pass on the hidden 40-day case. Partial credit for a port that matches the original on a short case and passes the reproducibility line, or one that is accurate but misses the time goal by up to three times.
