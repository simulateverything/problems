---
id: kinetic-jet-feedback-massive-halos
title: A kinetic jet feedback model for massive halos
short: A model in which black holes launch narrow jets of gas, instead of heating it evenly, so the feedback reaches the hot halo gas far from the centre.
field: cosmology
tags:
- agn
- jets
- kinetic-feedback
- galaxy-clusters
- subgrid
difficulty: 56
benchmark: needed
status: open
reviewed: false
unlocks: Hot gas profiles in clusters could be predicted from a physical jet model, which would connect black hole feedback to X-ray surveys.
target:
- metric: Hot gas density profile of halos above 10¹⁴ solar masses vs public X-ray cluster profiles
  goal: within 10% at radii from 0.1 to 1 times the virial radius
- metric: Jet power vs black hole accretion rate in a high-resolution jet reference run
  goal: within 0.3 dex
- metric: Wall time for a 200 Mpc box to z = 0, one 64-core CPU node
  goal: ≤ 2 weeks
compute: A CPU cluster for the box runs. Jet reference runs need a high-resolution set-up on a smaller allocation.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Black holes in massive galaxies produce jets, narrow streams of plasma that carry energy far from the centre. A simulation that heats gas evenly near the black hole may miss the outflow that reaches the hot halo gas. The shape of that gas, measured by X-ray surveys, depends on how far the energy reaches.

A kinetic jet model puts momentum into gas along a chosen direction, usually in two opposite cones. The direction, speed and power of the jet must be set, and each choice affects the halo. Jets at low resolution can be heated too fast or too slow, depending on how the cone is sampled.

The ask: a jet feedback model that matches a high-resolution jet, and reproduces the hot gas profile of massive halos within a set tolerance.

## Why it matters

Cluster groups use hot gas profiles to test feedback and to set up X-ray analyses. On day one, a team would run a set of massive halos with this model and compare their profiles with public X-ray data.

## The benchmark

Status: **needed**.

The reference is a high-resolution jet simulation of an isolated halo, and the X-ray profiles come from public cluster measurements. Test boxes use seeds chosen after the model is frozen. The harness reports the hot gas profile error between 0.1 and 1 times the virial radius, the jet power error against the reference, and the wall time for a 200 Mpc box on one 64-core CPU node.

## What exists today

Kinetic jet models have been used in a few simulation codes, and they reproduce some properties of cluster gas. Their resolution requirements are high, and the jet direction is often set by a fixed rule. Many large simulations use thermal feedback instead, and the effect of jets on cluster profiles is shown in a limited number of studies.

## Where to start

Build a high-resolution jet in an isolated halo and measure the jet power against the black hole accretion rate. Then set up the same jet in a coarse run and find which sampling of the cone gives the right power. Once the jet works in the isolated halo, run a set of massive halos and compare the hot gas profiles with public X-ray data. Check the wall time for a 200 Mpc box on one node.

## What counts

A solution meets the target when the profile, jet power and wall time lines are all met. Partial credit goes to a jet model that meets the power line in the isolated halo, or one that meets the profile line for a single halo mass.
