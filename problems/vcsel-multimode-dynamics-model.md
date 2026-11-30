---
id: vcsel-multimode-dynamics-model
title: Multimode dynamics model for VCSEL chip lasers
short: A model of the several light patterns that a small vertical-cavity chip laser can emit at once, and how those patterns shift as the device heats up.
field: photonics
tags:
- vcsel
- transverse-modes
- multimode
- laser-dynamics
- thermal
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Sensor and optical data-link makers could predict which beam patterns a VCSEL will emit and keep its output stable, before running a large set of device tests.
target:
- metric: Threshold current and emitted power, against measured light-current data for a set of published VCSELs
  goal: Within 5 % of the measured threshold
- metric: Lasing transverse modes at each current, against measured near-field and spectral data for the same devices
  goal: Correct mode set for ≥ 90 % of the test devices
- metric: Wall time for one current sweep of 20 points on a 2D transverse grid, one H100 GPU
  goal: ≤ 10 min
compute: A GPU for each device sweep. Several transverse modes and a heat model are solved on a grid, which is the main cost.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A vertical-cavity surface-emitting laser, or VCSEL, is a tiny chip laser that emits light straight up from its surface. VCSELs are used in face recognition sensors, optical mice and short data links. Their cavity is wide enough to support several light patterns, called transverse modes, at once.

Which mode lases, and how the modes share power, depends on the current, the shape of the aperture and the heat in the device. As the chip warms, the gain and the mode shape shift, and the laser can jump between modes. This jumping adds noise and can hurt a data link. Most designers handle it with measurement and rules of thumb.

The ask is an open model that solves the mode fields, the carrier distribution and the heating together over a transverse grid. It should match threshold and mode content for several published devices, and show how the lasing modes move with current and temperature.

## Why it matters

VCSEL designers and sensor makers would use it on day one. They would change the oxide aperture size or the mirror design, and see whether the laser stays in one stable mode over its working range. That decides which devices go to a test batch.

## The benchmark

Status: **needed**.

Reference data are published light-current curves and near-field or spectral measurements for several VCSEL designs that report aperture size and mirror structure. A set of devices kept as a hidden set by the benchmark keepers, with structures not released to developers, tests whether the code generalizes. Full-wave reference mode data come from a trusted solver run on the same structure. The harness compares thresholds and mode sets with the data, and times one sweep on the reference GPU.

## What exists today

Commercial laser simulation tools model VCSEL modes and thermal effects, and academic groups have published many device-specific models. Open tools that treat the full mode, carrier and heat coupling for general devices are less common, and published models often do not state the device data they used. Thresholds are usually matched well, but mode switching with temperature is harder to predict.

## Where to start

Begin with a single-mode, one-dimensional model of a simple VCSEL at a fixed temperature, and match its threshold to a published device. Add the transverse modes using a standard expansion on a small grid. Then add a heat equation driven by the drive current, and check the temperature rise against a published thermal measurement. Last, let the carriers and the temperature feed each other, and compare the mode switching with a measured device.

## What counts

Meeting the target needs threshold, mode set and speed together. Partial credit goes to a model that matches the threshold of one published VCSEL, and to one that predicts the correct mode set for a single device across its current range.
