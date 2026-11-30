---
id: josephson-parametric-amplifier-harmonic-balance
title: Harmonic balance solver for large parametric amplifier designs
short: A solver that predicts the gain and bandwidth of a superconducting amplifier with thousands of junctions in one run.
field: quantum-tech
tags:
- superconducting
- amplifier
- josephson junction
- harmonic balance
- nonlinear circuit
- readout
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Designers could tune large travelling-wave amplifiers on a computer, and reach the desired gain and bandwidth with fewer fabrication runs.
target:
- metric: Gain vs measured devices on held-out amplifiers, mean absolute error across the band
  goal: ≤ 1 dB
- metric: Bandwidth at 3 dB gain vs measured devices on held-out amplifiers, relative error
  goal: ≤ 10%
- metric: Wall time for one amplifier design with 2000 junctions, one 16-core CPU node
  goal: ≤ 5 min
compute: Each design evaluation should run on a single multi-core CPU node. Validation requires a set of measured amplifiers and a reference solver run on the same designs.
starting_points:
- name: scqubits
  url: https://github.com/scqubits/scqubits
  note: Open package for the Josephson junction spectra and nonlinear elements that a harmonic balance model builds on.
- name: QuTiP
  url: https://github.com/qutip/qutip
  note: Open toolkit for quantum systems with routines for driven nonlinear dynamics, useful for checks in small cases.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A parametric amplifier uses Josephson junctions to boost a weak microwave signal without adding much noise. Qubit readout depends on these amplifiers, and their gain and bandwidth set how fast and how well a qubit can be read. Newer designs use long chains of junctions, travelling-wave devices, to get more gain across a wider band. Each junction is nonlinear, and the pump tone mixes with the signal in many ways.

A common approach is harmonic balance, which solves for the response at all the frequencies that mix together. Its cost grows quickly with the number of junctions and the number of mixing products, so large designs can be slow to simulate.

The open problem is a harmonic balance solver that handles designs with thousands of junctions and predicts gain and bandwidth that match measured devices.

## Why it matters

Amplifier designers use this simulation to choose junction numbers, pump power and line impedance before fabrication. A faster solver makes it practical to tune the whole device, not just a short section, and to explore designs that are hard to make by hand.

## The benchmark

Status: **needed**.

Reference gain curves come from measured travelling-wave amplifiers with known junction counts and pump settings, measured at a cryogenic stage. The held-out set contains devices fabricated after the solver is frozen, with different junction layouts and pump frequencies. The harness reports the mean gain error across the band and the bandwidth error, and the time for one 2000-junction design on a 16-core CPU node.

## What exists today

Harmonic balance tools for Josephson circuits exist in several open and research codes, and they reproduce gain for small devices. The cost grows quickly with junction count and the number of pump harmonics, so designs with thousands of junctions are slow in current workflows. Full transient simulation is accurate but slower. The honest status is that small devices are well handled, and large travelling-wave designs need a faster and tested method.

## Where to start

Write the nonlinear response of each junction in closed form, and set up a harmonic balance system with a few pump harmonics. Use a preconditioned iterative solver that exploits the chain structure of the amplifier. Check the gain on a short device against a transient simulation, then increase the junction count and measure the time. Calibrate the loss on one measured amplifier and keep a second for the test.

## What counts

Meets the target when the gain and bandwidth lines are met on held-out amplifiers and the time line is met for a 2000-junction design. Partial credit is given for a solver that meets the gain line on short devices only, or that meets the time line with a gain error above the target.
