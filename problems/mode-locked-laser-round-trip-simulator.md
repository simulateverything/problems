---
id: mode-locked-laser-round-trip-simulator
title: A round-trip simulator for mode-locked laser cavities
short: A fast model of a laser that emits short light pulses in a steady train, used to check how stable the train is before the laser is built.
field: photonics
tags:
- mode-locking
- laser-cavity
- pulse-train
- round-trip-model
- laser-design
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Builders of frequency combs and ultrafast lasers could test a cavity layout and see whether it locks into clean pulses, instead of tuning hardware by trial.
target:
- metric: Steady pulse width and repetition rate, against a reference split-step run of the same cavity, for a set of solid-state and fibre test cavities
  goal: Within 5 % in pulse width and 10⁻⁴ in repetition rate
- metric: Relative intensity noise above 1 kHz, against a published measurement on a benchmark cavity
  goal: Within 3 dB of the measured spectrum over the band
- metric: Wall time to reach steady state for one cavity, one 64-core CPU node
  goal: ≤ 2 min
compute: One multi-core CPU node per run. Each run tracks thousands of round trips, and a design study needs many runs.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A mode-locked laser emits a train of very short light pulses, each only picoseconds or femtoseconds long. Such lasers make optical clocks, frequency combs and tools for precise measurement. The pulses form when the cavity balances gain, loss and a nonlinear element that favours short bursts of light.

A simulator usually works round trip by round trip. It adds gain, applies loss and nonlinearity, and checks whether the pulse returns the same way. That is simple in principle, but the steady state can take many thousands of round trips. Small errors in the model can produce a pulse train that looks clean but drifts, or breaks up into noise.

The ask is a fast round-trip solver for common mode-locked cavities, built on a pulse model that is checked against full propagation runs and published noise measurements. It should find the steady pulse, report its width and repetition rate, and flag cavities that are unstable or noisy.

## Why it matters

Laser engineers and frequency comb builders would use it on day one. They would set the cavity length, gain and loss, and get a pulse width and noise estimate in minutes. They would use it to pick a design to build, and to avoid cavities that will not lock.

## The benchmark

Status: **needed**.

Reference pulses come from full split-step or time-domain propagation of the same cavity, run to convergence. For noise, published measurements of relative intensity noise on standard cavities give an experimental check. A hidden set of cavity designs, with parameters not released to developers, to test whether the code generalizes.

The harness reports pulse width, repetition rate and noise spectrum for each cavity, and times one run on the reference CPU node.

## What exists today

Commercial laser design suites and several academic codes simulate mode-locked cavities. Round-trip models are fast for simple cavities and match experiments well for standard designs. They are weaker for cavities with several nonlinear elements, strong dispersion changes, or low-frequency noise. An open tool that covers those cases, with published checks, is still missing.

## Where to start

Start with a single-pulse round-trip model for a fibre or solid-state cavity, including gain, loss, a saturable absorber and dispersion. Find the steady pulse with a standard fixed-point loop and check it against a split-step reference. Then add quantum noise to get the noise spectrum, and compare with one published measurement. Once the steady state matches, add a second nonlinear element and test stability. Keep the cavity description in a text file so that new designs need no code changes.

## What counts

Meeting the target needs the pulse match, the noise match and the speed on the stated hardware together. Partial credit goes to a steady-state solver that matches the reference pulse, and to a noise model that matches one published spectrum.
