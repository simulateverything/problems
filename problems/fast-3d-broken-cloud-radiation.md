---
id: fast-3d-broken-cloud-radiation
title: Radiation from broken clouds in coarse climate models
short: A fast correction for the sunlight that broken, three-dimensional clouds reflect, which coarse models describe as flat layers.
field: climate
tags:
- 3d radiative transfer
- broken clouds
- cloud shadows
- radiation
- climate models
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Climate models could get the sunlight reflected by cumulus fields right, where flat-layer radiation is known to be biased.
target:
- metric: Reflected and absorbed sunlight over a broken cumulus field, against a three-dimensional Monte Carlo reference on hidden fields (relative error)
  goal: ≤ 5 %
- metric: Global mean cloud radiative effect in a climate run, against the three-dimensional reference (difference)
  goal: ≤ 0.5 W/m²
- metric: Cost per column compared with the standard one-dimensional radiation, one 64-core CPU node
  goal: ≤ 1.3 times the standard cost
compute: A few GPU-weeks for the three-dimensional Monte Carlo references. Climate tests need a few CPU-weeks.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Climate models treat each cloud layer as a flat sheet that covers part of a grid box. Real cumulus clouds are lumps with gaps. Sunlight can slip past the sides of a cloud, and clouds shade each other. This three-dimensional effect changes the sunlight reflected by the cloud field.

The flat-layer approximation is cheap and works well for thick decks. For broken cumulus, it can get the reflected sunlight wrong by a large amount, and the error depends on the cloud size, spacing and sun angle. Full three-dimensional calculations are accurate but far too costly to run in a climate model.

This problem asks for a fast correction to the flat-layer radiation that captures the three-dimensional effect. It should match three-dimensional references on hidden cloud fields and keep the climate run's cloud radiative effect close to the reference.

## Why it matters

Climate modellers would use it on day one to reduce the bias in cumulus radiation. Shallow cumulus cover is one of the larger sources of spread in how clouds respond to warming.

## The benchmark

Status: **needed**.

The reference is three-dimensional Monte Carlo radiative transfer on a set of broken cumulus fields from large-eddy simulations, with a range of sun angles and cloud sizes. The benchmark keepers hold back a hidden set of fields, generated after the correction is frozen. The harness reports the reflected sunlight error on the hidden fields, the climate run cloud radiative effect and the cost on one 64-core CPU node.

## What exists today

Some research has shown how three-dimensional effects change reflected sunlight, and a few correction schemes exist for climate models. They capture the mean effect but not the dependence on sun angle and cloud size. Climate models mostly use flat-layer radiation, and its bias in cumulus regions is documented.

## Where to start

Generate three-dimensional references for a set of cumulus fields with a range of cloud sizes and sun angles. Compare the flat-layer result with the reference and measure the bias as a function of cloud cover and sun angle. Fit a correction to the flat-layer fluxes that uses cloud cover and the sun angle. Test on fields held back from fitting, then in a single-column run.

## What counts

Meets the target if all three lines pass on hidden fields. Partial credit for a correction that passes the flux line at one sun angle, or one that improves the reflected sunlight in cumulus fields but not for thick stratocumulus.
