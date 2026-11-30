---
id: readout-line-transmission-simulator
title: Circuit simulator for readout resonators and cryogenic lines
short: A fast simulator for the readout resonator and the microwave lines around it, including the small reflections that distort measurements.
field: quantum-tech
tags:
- superconducting
- readout
- microwave
- transmission line
- resonator
- cryogenics
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Lab groups could fit their readout data to a model that already includes cable reflections, instead of correcting the trace by hand.
target:
- metric: Transmission S21 vs vector network analyzer data on held-out cooldowns, root mean square error
  goal: ≤ 0.5 dB
- metric: Resonance frequency error vs measured data on held-out cooldowns
  goal: ≤ 50 kHz
- metric: Time for a 1000-point frequency sweep, one laptop CPU
  goal: ≤ 1 s
compute: A laptop can run the model. Validation needs measured sweeps from at least a few different cryostat setups.
starting_points:
- name: scqubits
  url: https://github.com/scqubits/scqubits
  note: Open package with circuit tools that can be extended to model a resonator coupled to a readout line.
- name: QuTiP
  url: https://github.com/qutip/qutip
  note: Open Python toolkit for quantum systems that can handle the coupled oscillator and line models.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A superconducting qubit is read out by a resonator that is coupled to a microwave line. The measured transmission looks like a sharp dip at the resonance. Real traces are distorted by impedance mismatches in cables, connectors and amplifiers. These small reflections make standing waves, which tilt and ripple the trace. If they are not removed, the fitted resonance frequency and quality factor are off.

Labs usually correct for these effects with ad hoc fits. The correction works for one cooldown and often breaks on the next, when the cables have moved.

The open problem is a simulator that models the resonator and the whole microwave chain together. It should reproduce measured transmission across different cryostat setups and be fast enough to run inside a fitting loop.

## Why it matters

Experimentalists fit readout data every day. A model that includes the line reflections gives more accurate resonance frequencies and coupling values, which feed into the qubit calibration. That saves time on every cooldown.

## The benchmark

Status: **needed**.

Measured transmission data come from vector network analyzer sweeps of readout resonators across several cooldowns and two or more cryostat wiring setups. The model is fitted on some cooldowns and tested on separate ones taken later, with the line lengths and attenuation values fixed from separate measurements. The harness compares the modelled and measured complex transmission and reports the time for a 1000-point sweep on a laptop CPU. The held-out part is a hidden set kept back by the benchmark keepers, and it is generated after the code is frozen.

## What exists today

Circuit fits for a resonator with a fixed background are widely used and are fast. They can include a simple linear cable delay and tilt, but they do not capture multiple reflections or the full chain of amplifiers and filters. General microwave network tools can model the chain, but they are not tied to the resonator fit that experimentalists use. A simple open tool that does both in one fit is a useful but missing link.

## Where to start

Represent each cable and component as a two-port network with measured or specified parameters, and cascade them with the resonator model. Fit the resonance frequency and coupling with the full chain included, and compare the result with a plain fit on the same data. Test on at least two different wiring setups, so that the model does not learn one lab's cables.

## What counts

Meets the target when the transmission and resonance lines are met on held-out cooldowns and the speed line is met on a laptop. Partial credit is given for a model that matches the shape of the trace but not the absolute level, or that meets the accuracy lines but takes more than one second per sweep.
