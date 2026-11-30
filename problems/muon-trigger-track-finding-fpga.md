---
id: muon-trigger-track-finding-fpga
title: Muon track finding for a hardware trigger
short: Muons leave tracks in the outer layers of a detector, and this tool finds those tracks fast enough for a hardware trigger to use them.
field: particle
tags:
- muon trigger
- track finding
- fpga
- trigger
- muon detector
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Hardware triggers could select muons using momentum estimates close to the offline values, which would cut the rate of low-value muon events.
target:
- metric: Efficiency for muons above 20 GeV that cross the muon stations, against the generator truth, on fresh simulated events
  goal: ≥ 95 %
- metric: Momentum resolution against the offline muon reconstruction, on the same events
  goal: within 10 % of the offline value
- metric: Latency for one event, from input to output, measured on one FPGA hardware board
  goal: ≤ 2 µs
compute: An FPGA development board, a firmware toolchain, and a set of simulated muon and background events. An attempt is several months of work by a small team.
starting_points:
- name: hls4ml
  url: https://github.com/fastmachinelearning/hls4ml
  note: Shows how fixed-latency firmware is built from a model, a pattern this trigger would also need.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Muons are charged particles that pass through the whole detector and reach its outermost layers. They are a clean signal for many searches, and the hardware trigger uses them to decide which events to keep. The trigger must find the muon tracks in the outer layers and estimate how much each muon bends in the magnetic field, which gives its momentum.

The offline reconstruction does this well, but it uses information that is too slow to collect in the trigger. The trigger sees hits from a limited set of layers, and its estimate of the bending is coarser. At low momentum, muons from background can be mistaken for signal, and the trigger rate rises.

The task is to build a muon track finder that runs in a hardware trigger within about two microseconds, and that gives momentum estimates close enough to the offline ones to lower the rate of low-value muon events.

## Why it matters

Trigger teams use muon selections in nearly every search. On day one, a team could run the new track finder on simulated events and compare its efficiency and momentum estimates with the current trigger.

## The benchmark

Status: **needed**.

The reference is the generator truth and the offline muon reconstruction. Simulated muon and background events are generated after the code is frozen. The harness reports efficiency, momentum resolution against the offline values, and latency measured on one FPGA hardware board.

## What exists today

Hardware muon triggers in large experiments use look-up tables and simple track patterns. They are fast and reliable, and their momentum estimates are coarser than the offline ones. Firmware track finders with better momentum estimates have been studied, but a finder that meets the efficiency, resolution and latency goals together on a full muon system is not yet standard.

## Where to start

Simulate muon and background events, and measure the efficiency and momentum resolution of a simple pattern-based trigger. Then try a finder that uses more layers and a fast fit to estimate the bending, and check its latency with the firmware tools. Reduce the precision of the fit until it fits the time budget, and compare the momentum estimates with the offline values. Test the finder on a sample generated after the code is frozen.

## What counts

A solution meets the target if its efficiency, momentum resolution and latency meet all three goals. Partial credit is given for a firmware finder that meets the latency and efficiency goals with a worse momentum resolution, with the resolution reported.
