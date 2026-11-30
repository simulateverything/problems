---
id: runaway-beam-whistler-wave-stability
title: Stability model of runaway electron beams against plasma waves
short: A model of whether a beam of nearly light-speed electrons in a fusion plasma can be calmed by naturally occurring waves, and how fast.
field: plasma
tags:
- runaway electrons
- waves
- instability
- whistler
- kinetic
difficulty: 66
benchmark: needed
status: open
reviewed: false
unlocks: Mitigation by plasma waves could be assessed for each scenario, and the beam's behavior predicted before a costly test.
target:
- metric: Growth or damping rate of the beam-driven wave vs a reference kinetic dispersion solver, benchmark cases, relative difference
  goal: ≤ 10 %
- metric: Beam energy decay rate vs a reference kinetic code, held-out case, relative difference
  goal: ≤ 25 %
- metric: Time per scenario, one 64-core CPU node
  goal: ≤ 10 min
compute: Kinetic dispersion and Fokker-Planck calculations on a CPU cluster for the reference set. The model is meant to run per scenario on one node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A runaway electron beam can be unstable. Its fast electrons can drive plasma waves, called whistler waves here, and the waves can scatter the beam electrons and slow them. If the waves are strong enough, they could reduce the beam energy before it reaches the wall. Whether this happens depends on the beam, the plasma density and the magnetic field.

The wave and beam problem is a kinetic one, with a dispersion relation that depends on the full distribution of the fast electrons. Kinetic codes can solve it, but a scan over beam energy and density is costly. The wave-driven transport and the collisions must be followed together over time.

The problem asks for a model that predicts the wave growth and the beam energy decay for a given beam, checked against a reference kinetic code on held-out cases.

## Why it matters

Disruption researchers look for ways to shrink runaway beams without adding more gas or cooling. On day one, a team could check whether a beam in a given plasma is likely to be calmed by waves, or whether mitigation must act otherwise.

## The benchmark

Status: **needed**.

The reference is growth or damping rates from a kinetic dispersion solver and beam energy decay from a reference kinetic code, for a set of beam energies and densities. The held-out cases are generated after the model is frozen. The harness reports the rate and decay errors on that set, and times one scenario on one 64-core node.

## What exists today

Kinetic dispersion solvers and runaway codes that include wave effects exist and are checked on simple cases. Their use in full scenarios is limited by cost. Simple estimates of wave damping of beams are used in planning, but they assume a beam distribution that may not hold during a disruption.

## Where to start

Start with a monoenergetic beam in a uniform plasma and reproduce the dispersion relation. Then add the beam energy spread and compare the growth rate. Move to the time-dependent decay, and test the held-out cases once the model is frozen. Report the beam energies and densities where the model departs from the kinetic reference.

## What counts

A model that meets the rate, decay and timing targets on the held-out cases meets the problem. Partial credit goes to a correct growth rate for a monoenergetic beam, or a decay model that matches the reference on one scenario only.
