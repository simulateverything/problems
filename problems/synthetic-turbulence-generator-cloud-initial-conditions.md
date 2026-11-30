---
id: synthetic-turbulence-generator-cloud-initial-conditions
title: Synthetic turbulence generator matched to observed cloud spectra
short: A tool that makes random but realistic turbulent gas for the start of a cloud simulation, so that its motions match what telescopes measure.
field: astrophysics
tags:
- turbulence
- initial conditions
- molecular clouds
- spectra
- simulation setup
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Cloud simulations could start from a turbulent state that matches a chosen observed cloud, so that differences in outcome come from the physics under test.
target:
- metric: Velocity power spectrum of the generated field versus the target spectrum, maximum relative error across the inertial range
  goal: ≤ 5 %
- metric: Generation time for a 512³ box, one H100 GPU
  goal: ≤ 1 min
- metric: Licence of the code
  goal: OSI-approved licence, builds from source
compute: Generating a box takes a minute on a GPU, and checking spectra takes a few minutes on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Simulations of star-forming clouds start from a turbulent gas state. The way the motions are distributed across scales affects which parts of the cloud collapse first, and so affects the stars that form. Observers measure this distribution from the widths of spectral lines, and simulations should start from the same distribution.

Generating a random field with a given spectrum is simple in principle. Doing it for a box with the right spectrum, with the right degree of compressive motion and without artificial patterns, takes some care. Many setups use a generator that is not checked against the spectrum it was meant to produce.

The problem asks for a tool that generates turbulent velocity fields matched to a target spectrum, with a chosen mix of compressive and solenoidal motion. It must reproduce the target spectrum and should run quickly on a graphics card.

## Why it matters

Cloud modellers use the generator to set up their simulations. Matching observed spectra makes it possible to compare simulated and observed clouds on the same footing.

## The benchmark

Status: **needed**.

Reference spectra are target spectra from published measurements of molecular clouds, and the analytic spectrum of an ideal random field. The benchmark keepers keep a held-out set of target spectra, chosen after the generator is frozen, that the generator is not tuned on. The harness reports the spectral error on the analytic test and on the held-out set, and times generation on the stated GPU.

## What exists today

Several public and private generators produce turbulent fields for cloud setups. Most reproduce the target spectrum for a standard case, but their accuracy at other spectral slopes and in the compressive fraction is less often documented. Artificial periodicity can appear in small boxes.

## Where to start

Write a generator that builds the field in Fourier space with a chosen spectrum and a chosen split between compressive and solenoidal motion. Check the spectrum for several slopes and boxes. Test for periodic artifacts and remove them if present. Compare the generated spectra with the held-out targets. Publish the generator with its tests.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a generator that meets the spectral line for the standard slope, and to a documented test for periodic artifacts.
