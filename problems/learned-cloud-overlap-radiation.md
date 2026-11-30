---
id: learned-cloud-overlap-radiation
title: How cloud layers overlap in the radiation calculation
short: A rule for how clouds stacked in a model column overlap each other, which changes how much sunlight the column reflects.
field: climate
tags:
- cloud overlap
- radiation
- subgrid clouds
- machine learning
- column physics
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Models could get the sunlight reflected by stacked cloud layers right without a separate cloud resolving calculation.
target:
- metric: Shortwave and longwave fluxes for stacked cloud layers, against a Monte Carlo or fine-layer reference on hidden profiles (relative error)
  goal: ≤ 3 %
- metric: Global mean cloud radiative effect in a climate model run, against the reference scheme (difference)
  goal: ≤ 0.5 W/m²
- metric: Cost per column compared with the standard overlap assumption, one 64-core CPU node
  goal: ≤ 1.2 times the standard cost
compute: A few GPU-days to build the reference Monte Carlo fluxes. Tests in a climate model need a few CPU-weeks.
starting_points:
- name: ecRad
  url: https://github.com/ecmwf-ifs/ecrad
  note: A radiation code with several overlap options, to compare against and to test a learned rule in.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Clouds in a model column are stacked, and each layer may be cloudy or clear. How the layers overlap decides how much sunlight the column reflects. If clouds line up in the vertical, they block more light. If they are staggered, they block less. Models must assume an overlap for every column they run.

Climate models use a few simple overlap assumptions, such as maximum or random overlap. Observations show that real clouds fall between these extremes, and the right answer depends on the cloud type, the layer spacing and the wind. The assumed overlap changes the cloud radiative effect by an amount that matters for the energy budget.

This problem asks for an overlap rule that depends on the local cloud structure. It should match Monte Carlo fluxes on hidden profiles and give a better cloud radiative effect in a climate run.

## Why it matters

Radiation developers and climate scientists would use it on day one to reduce the error in cloud radiative effect. It would also help satellite and observation teams interpret reflected sunlight from clouds.

## The benchmark

Status: **needed**.

The reference is Monte Carlo radiative transfer on a set of cloud profiles from high-resolution simulations and observations. The benchmark keepers hold back a hidden set of profiles, generated after the rule is frozen. The harness reports the flux errors on the hidden profiles, the global cloud radiative effect difference in a climate run and the cost on one 64-core CPU node.

## What exists today

Radiation codes in climate models use fixed overlap assumptions, and some offer a choice of overlap. Several studies have fitted overlap rules to observations or to high-resolution data. Results depend on the cloud type and the layer spacing. A rule that works across all these settings in a climate run is not established.

## Where to start

Generate Monte Carlo fluxes for a set of cloud profiles, and compare each simple overlap assumption with the reference. Find which profile features, such as layer spacing and cloud thickness, explain the error. Fit a rule with a few parameters, or a small network, that uses those features. Test in a single column first, then in a short climate run.

## What counts

Meets the target if all three lines pass on hidden profiles. Partial credit for a rule that passes the flux line on one cloud type, or one that improves the cloud radiative effect in a climate run but misses the column flux line.
