---
id: online-tracker-alignment-calibration
title: Keeping a silicon tracker aligned while data is being taken
short: Detector parts move slightly over time, and this tool updates their positions during data taking so that track measurements stay accurate.
field: particle
tags:
- detector alignment
- calibration
- tracking
- real time
- silicon
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Tracks could be accurate from the start of each data run, and calibration would no longer have to wait for an offline pass over the data.
target:
- metric: Mean displacement of reconstructed module positions from the offline alignment, on fresh simulated data with a known random misalignment of 50 μm per module
  goal: ≤ 5 μm
- metric: Time from the start of a data run to a stable alignment, with 10⁶ tracks per minute, one 64-core CPU node
  goal: ≤ 15 min
- metric: Track momentum bias at 100 GeV, against a perfectly aligned simulation, on the same events
  goal: ≤ 0.5 %
compute: A CPU cluster, simulated detector data with known misalignments, and a stream of tracks at the rate of a real run. An attempt is a few months of work.
starting_points:
- name: Acts
  url: https://github.com/acts-project/acts
  note: Open tracking software with a geometry and fitting framework that an alignment code can be built on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A silicon tracker is built from thousands of modules, and each must be placed to within a few micrometres for accurate momentum measurements. The modules can shift slightly as the detector cools, warms or is moved, so their positions must be recalibrated. The usual method is an offline alignment, which runs over a large set of tracks after the data is collected.

This means that the first hours of data are reconstructed with positions that may be slightly wrong. If the shifts are large or change quickly, the momentum measurements suffer, and the offline pass takes time to finish. An online alignment would fix this, but it must work on a stream of tracks, with limited statistics for each module and a fixed time budget.

The task is to build an online alignment method that tracks the module positions over a run and reaches an accuracy close to the offline alignment within minutes.

## Why it matters

Tracking calibration teams use alignment for every data run. On day one, a team could run the online method on a simulated run with known shifts and check the residuals against the offline result.

## The benchmark

Status: **needed**.

Simulated tracks are generated with known random module displacements, and a perfectly aligned simulation is used as the reference. The sample is generated after the code is frozen. The harness reports the displacement of the fitted module positions from the injected values, the time to a stable alignment, and the momentum bias.

Timing is measured on one 64-core CPU node with a stream of 10⁶ tracks per minute.

## What exists today

Offline alignment codes in large experiments use millions of tracks and a global least-squares fit. They are accurate and well tested. Online calibrations exist for some quantities, such as the overall magnetic field and simple time-dependent shifts, but a full online module alignment that matches offline accuracy is not yet common.

## Where to start

Simulate a run with known module shifts that change over time, and measure how much the momentum bias grows without alignment. Then implement a simple sequential update of the module positions from residuals, and compare its result with a global fit on the same tracks. Add a check that stops the update when statistics are too low, and test the method on a shift that changes during the run.

## What counts

A solution meets the target if its displacement error is at most 5 μm, its time to a stable alignment is at most 15 minutes, and its momentum bias is at most 0.5 %. Partial credit is given for an online alignment that meets the displacement goal after a longer time, with the time reported.
