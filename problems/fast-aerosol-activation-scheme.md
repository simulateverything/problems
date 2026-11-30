---
id: fast-aerosol-activation-scheme
title: A fast scheme for which aerosols become cloud droplets
short: A quick rule that tells a climate model how many aerosol particles turn into cloud droplets as air rises, without a slow calculation for each particle.
field: climate
tags:
- aerosol activation
- kohler theory
- cloud droplets
- parameterization
- climate models
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Climate models could represent how pollution changes clouds with far less guesswork about aerosol size and chemistry.
target:
- metric: Droplet number after activation, against a detailed parcel model run with the full aerosol size distribution (relative error)
  goal: ≤ 10 % across the tested range
- metric: Behaviour on held-out aerosol populations the scheme was not fitted to (relative error of droplet number)
  goal: ≤ 20 %
- metric: Wall time for 10⁶ calls of the scheme, one 64-core CPU node
  goal: ≤ 10 s
compute: Small. Development takes weeks on a laptop. Checking against a parcel model needs a few CPU-hours.
starting_points:
- name: CESM
  url: https://github.com/ESCOMP/CESM
  note: A climate model that already contains a closed-form activation scheme to compare against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When humid air rises and cools, water vapour condenses onto tiny airborne particles. Only some particles become cloud droplets, and which ones depends on their size and how well they attract water. This is called activation, and it sets how many droplets a cloud has.

The number of droplets controls how bright a cloud is and how soon it rains. Detailed parcel models can work this out exactly, but they are far too slow to run in every grid box of a climate model. So models use shortcut formulas that make assumptions about the particles.

This problem asks for a closed-form or nearly closed-form scheme that matches a detailed parcel model across many aerosol types and updraft speeds, and that is fast enough to run everywhere in a climate model.

## Why it matters

Climate scientists use activation schemes to estimate how much aerosol pollution changes clouds and their cooling effect. Teams running regional and global models would use an accurate, fast scheme on day one, in place of a crude one that they currently tune by eye.

## The benchmark

Status: **needed**.

The reference is a detailed parcel model run on a set of aerosol populations, with several size distributions, chemical mixtures and updraft speeds. A part of these populations is held out: the team generates them after the scheme is frozen. The harness reports droplet number errors on the training set and on the held-out set. It also times 10⁶ calls on one 64-core CPU node.

## What exists today

Widely used closed-form schemes, such as the Abdul-Razzak and Ghan family, run quickly inside climate models. They assume particles are soluble and well mixed, and they can miss the effects of organic films and very fine or very coarse particles. Detailed parcel models are accurate but too slow for model grid boxes. The gap is largest for mixed and complex aerosol populations.

## Where to start

Begin with the existing closed-form scheme and measure where it fails against a parcel model. Find which inputs, such as the hygroscopicity of each mode or the updraft speed, explain most of the error. Add a correction term for those inputs and fit it on a set of parcel runs. Keep the formula simple enough that it can be vectorised. Test on populations you did not use for fitting.

## What counts

Meets the target if all three lines pass on held-out populations. Partial credit for a scheme that beats the standard closed-form scheme on the training set, or one that is accurate but within ten times the time goal.
