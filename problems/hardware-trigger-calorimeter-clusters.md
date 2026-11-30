---
id: hardware-trigger-calorimeter-clusters
title: Calorimeter cluster finding inside a hardware trigger
short: A hardware trigger must decide in about a microsecond whether to keep an event, and this tool finds the energy clusters in a calorimeter fast enough to meet that budget.
field: particle
tags:
- trigger
- fpga
- calorimeter
- clustering
- real time
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Hardware triggers could use calorimeter clusters, not only coarse energy sums, to select electrons, photons and jets with fewer false positives.
target:
- metric: Energy resolution of clusters from electrons at 50 GeV, against the offline reference reconstruction, on fresh simulated events
  goal: ≤ 2 % relative difference in the mean and the same width as the offline code within 10 %
- metric: Latency of the cluster finder for one event, from input to output, measured on one Xilinx Alveo U250 FPGA hardware board
  goal: ≤ 1 µs
- metric: Fraction of offline clusters above 10 GeV found by the trigger, on fresh simulated events
  goal: ≥ 99 %
compute: An FPGA development board of the kind used in trigger systems, a high-level synthesis toolchain, and a set of simulated calorimeter events. An attempt is a few months of work by a small team.
starting_points:
- name: hls4ml
  url: https://github.com/fastmachinelearning/hls4ml
  note: A tool for turning machine-learning models into FPGA firmware, which shows how to meet tight latency budgets; the clustering itself is a different problem.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A collider produces collisions far faster than the data can be recorded. A hardware trigger, built from electronics and FPGA chips, makes the first decision in about a microsecond. It looks at coarse information from the calorimeters, which measure the energy of electrons, photons and jets. Only events that pass are read out in full.

The trigger can only use a simple view of the calorimeter. Current systems often add up energy in fixed towers, which gives a rough answer. Finding clusters in the same way the offline software does would give a sharper decision, but the offline code is too slow for the budget, and the trigger hardware allows only a fixed pipeline of operations.

The task is to write a cluster finder for an FPGA that follows the offline clustering closely enough to make a useful decision within one microsecond.

## Why it matters

Trigger engineers use this to decide which events are kept. On day one, a trigger group could run the cluster finder on simulated events and compare its efficiency for electrons and jets with its current selection.

## The benchmark

Status: **needed**.

The reference is the offline calorimeter clustering, run on simulated electron, photon and jet events generated after the code is frozen. The harness compares the trigger clusters with the offline ones, and measures the latency from the firmware simulation on one Xilinx Alveo U250 FPGA.

## What exists today

Current hardware triggers use tower-based energy sums and simple cluster algorithms, which are fast and well tested. They are less precise than the offline reconstruction, and their efficiency for some objects is lower than offline. A cluster finder that is close to offline quality within the hardware latency is an open design problem.

## Where to start

Begin with the offline clustering code and a set of simulated events. Measure how well simple tower sums reproduce the offline clusters, and find where they fail. Then design a fixed-latency pipeline that finds seeds and grows clusters from neighbouring towers, and simulate it on the same events. Check the latency with the firmware tools before optimising the precision, and test the finder on events with different pileup levels.

## What counts

A solution meets the target if its cluster energy resolution is within the stated limits, its latency is at most 1 µs, and it finds at least 99 % of offline clusters above 10 GeV. Partial credit is given for a pipeline that meets the latency goal and improves on tower sums in energy resolution.
