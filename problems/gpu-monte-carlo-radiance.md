---
id: gpu-monte-carlo-radiance
title: A GPU Monte Carlo reference for light in clouds
short: A fast simulator that follows photons one by one through clouds, giving a reference answer for simpler radiation codes.
field: climate
tags:
- monte carlo
- radiative transfer
- photon transport
- gpu
- clouds
difficulty: 24
benchmark: needed
status: open
reviewed: false
unlocks: Developers of fast radiation codes could test them against a photon-level reference on every change.
target:
- metric: Reflected and transmitted fluxes through a cloud field, against an established Monte Carlo code on hidden cloud fields (relative error)
  goal: ≤ 0.5 %
- metric: Wall time for 10⁶ photons through a 128 by 128 by 64 cloud field, one H100 GPU
  goal: ≤ 60 s
- metric: Energy conservation across all photons in a run (absolute error in fraction of incoming energy)
  goal: ≤ 10⁻⁶
compute: A few GPU-days to build and test. Each reference case takes minutes on one GPU.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Sunlight entering a cloud is scattered and absorbed many times before it leaves. The total effect is set by the cloud's shape, its water content and the particles inside it. The most faithful way to work this out is to follow each photon as it moves through the cloud, with random steps and scattering events.

This Monte Carlo approach is exact in the limit of many photons, but it is slow. It is used rarely, mostly as a reference to test faster radiation codes. A few codes exist, but they run on CPUs and take a long time on large cloud fields.

This problem asks for a photon transport code on a graphics card. It should match an established Monte Carlo code on hidden cloud fields and conserve energy, and it should run a large cloud field in about a minute.

## Why it matters

Radiation developers would use it on day one to test their fast codes, and cloud physicists would use it to measure how much 3D cloud structure changes reflected sunlight.

## The benchmark

Status: **needed**.

The reference is an established Monte Carlo radiation code run on a set of cloud fields with different shapes, water contents and sun angles. A hidden set of cloud fields, generated after the GPU code is frozen, is held back by the benchmark keepers. The harness reports the flux error on the hidden fields, the energy conservation error and the wall time for 10⁶ photons on one H100 GPU.

## What exists today

Established Monte Carlo codes exist for cloud radiation and are used as references. They run on CPUs or on clusters and can take hours on large fields. Public GPU versions are not widely used. Radiation codes in models use simple one-dimensional approximations, which miss the effect of cloud shape.

## Where to start

Start from a simple Monte Carlo code with a single scattering medium, and check its energy conservation. Add the cloud field geometry and the sun angle, then compare with the reference on a small field. Use a good random number generator and keep the photon path loop in registers as far as possible. Use a separate estimator for each output flux.

## What counts

Meets the target if all three lines pass on the hidden fields. Partial credit for a code that matches the reference on small fields and conserves energy, or one that is accurate but misses the time goal by up to ten times.
