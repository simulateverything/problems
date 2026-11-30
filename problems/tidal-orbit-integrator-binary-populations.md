---
id: tidal-orbit-integrator-binary-populations
title: Fast orbit integrator with tides for large binary populations
short: A quick tool that follows how tides change the shape and spin of many binary orbits over long times, for population studies.
field: astrophysics
tags:
- tides
- binary orbits
- population
- integrator
- stellar binaries
difficulty: 24
benchmark: needed
status: open
reviewed: false
unlocks: Population studies could include tidal circularisation and spin-orbit coupling for every binary, instead of skipping tides or using a single approximate formula.
target:
- metric: Orbital period and eccentricity after a set time versus a high-accuracy reference integrator, for a set of test binaries, maximum relative error
  goal: ≤ 0.5 %
- metric: Wall time for 10⁶ binaries over a 10 Gyr evolution, one 64-core CPU node
  goal: ≤ 2 hours
- metric: Licence of the code
  goal: OSI-approved licence, builds from source
compute: The code runs on a CPU node. Checking it needs reference integrations on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Stars in close pairs raise tides on each other, much like the Moon raises tides on the Earth. Over time, these tides shrink and circularise the orbit and bring the stars' spins into line with it. The rate depends on the stars' structure and the orbit's shape, and it can decide whether a pair merges or stays apart.

Tides are often left out of population studies or handled with an approximate formula. Integrating the full tidal equations for each binary over billions of years is slow, and the stiffness of the equations makes simple solvers unreliable.

The problem asks for an integrator that follows tidal evolution accurately for large populations of binaries. It must agree with a high-accuracy reference on test cases, and it must be fast enough to run inside a population study over a Hubble time.

## Why it matters

Stellar population modellers need tidal evolution to predict which binaries merge and which circularise. The same integrator also helps in studies of close binaries that are observed to have circular orbits.

## The benchmark

Status: **needed**.

Reference orbits come from a high-accuracy integrator run on a set of test binaries with known tidal parameters. The benchmark keepers hold back a set of test binaries, chosen after the integrator is frozen, that the method is not tuned on. The harness compares orbital elements at the end of each test and times the population run on the stated CPU node.

## What exists today

Tidal evolution is included in several population codes, usually with simplified formulas for the rates. Integration of the full equations is used in research studies of individual systems. Few codes handle large populations with full tidal dynamics, and the accuracy of the simplified formulas for eccentric orbits is limited.

## Where to start

Write the tidal equations for the orbit and the stellar spins in a form that a stiff solver can handle. Use an adaptive step size keyed to the orbital period. Check the solver against a high-accuracy reference on test binaries, including highly eccentric ones. Run a population of binaries and time it on the stated node. Publish the code and test suite.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to an integrator that meets the accuracy line for circular orbits, and to a timing result for a smaller population on the stated node.
