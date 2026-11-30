---
id: gpu-batched-track-fit
title: A batched GPU Kalman fit for thousands of particle tracks
short: This tool takes the measured points along each particle path and computes the track's curve and direction, for many tracks at once on a graphics chip.
field: particle
tags:
- track fitting
- kalman filter
- gpu
- tracking
- detector
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Track fits could be run for every candidate in an event on a GPU, which would make the full tracking chain fast enough for real-time use.
target:
- metric: Maximum relative difference from the reference Kalman fit in track momentum and impact parameter, on 10⁵ fresh simulated tracks
  goal: ≤ 10⁻⁴
- metric: Wall time for 10⁶ track candidates with about 12 measurements each, one H100 GPU
  goal: ≤ 2 s
- metric: Wall time for the same candidates on one 64-core CPU node
  goal: ≤ 60 s
compute: A GPU workstation and a set of simulated track candidates. An attempt is a few weeks of work with GPU testing.
starting_points:
- name: Acts
  url: https://github.com/acts-project/acts
  note: Open tracking toolkit with a reference Kalman fitter that a batched GPU version can be checked against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

After a tracking program links the hits of one particle into a candidate, it must fit a smooth curve through them. The standard method is a Kalman filter, which moves along the candidate one detector layer at a time. At each layer it updates the estimate of the track's position, direction and momentum, and it accounts for the material that the particle has passed through, which bends and scatters it.

The fit is accurate and well understood, but it is run for every candidate, and an event may have thousands of them. Running each fit in sequence on a CPU is slow. A batched version would fit many tracks at once on a GPU, but the fit must be exact enough that momentum and impact parameter agree with the reference, including for tracks that scatter strongly.

The task is to write a batched GPU Kalman fit that matches the reference on fresh simulated tracks, and that fits millions of candidates in seconds.

## Why it matters

Tracking groups in every major experiment use track fits as a core step. On day one, a team could test the batched fit on its simulated candidates and check the momentum resolution against its current fitter.

## The benchmark

Status: **needed**.

The reference is a standard CPU Kalman fitter with the same detector geometry and material model. The test set is generated after the code is frozen, and includes low-momentum and high-scattering tracks. The harness compares the fitted momentum and impact parameter with the reference, and reports the largest relative difference.

Speed is measured on one NVIDIA H100 GPU and on one 64-core CPU node, with the same candidates.

## What exists today

The Kalman filter is the standard fitter in current tracking software, and its results are well tested. GPU fits exist in some collaborations, mainly for simple geometries and fixed numbers of layers. A general batched fit that handles real geometries and material effects and matches a CPU reference is not yet common in open software.

## Where to start

Build a test that fits a set of simulated candidates with the reference fitter and stores every intermediate state. Then write the fit for one candidate on the GPU and compare it step by step. Next, batch the fit over many candidates, and handle candidates with different numbers of layers by grouping them. Check the largest differences in the low-momentum and high-scattering cases. Finally, measure timing on the full sample.

## What counts

A solution meets the target if its largest relative difference is at most 10⁻⁴ and it meets both timing goals. Partial credit is given for a batched fit that matches the reference on simple geometries and is reported with its differences on the full geometry.
