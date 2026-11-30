---
id: galaxy-chemical-enrichment-yields
title: Chemical enrichment yields that match stellar abundances
short: A model of how stars return heavy elements to gas, tuned so that the mix of elements in galaxies matches what stars in the Milky Way show.
field: cosmology
tags:
- chemistry
- enrichment
- yields
- stellar-abundances
- galaxies
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Simulated galaxies could be compared with the chemistry of real stars, which would test star formation and gas flow at the same time.
target:
- metric: Abundance ratios of oxygen, iron and nitrogen vs observed stellar abundances in Milky Way-like galaxies
  goal: within 0.2 dex
- metric: Gas metallicity vs stellar mass relation vs a public galaxy survey compilation
  goal: within 0.1 dex
- metric: Cost of the enrichment step relative to the hydrodynamics step, one 64-core CPU node
  goal: ≤ 10%
compute: A CPU cluster for the galaxy runs. Yield tables are cheap to build once.
starting_points:
- name: IllustrisTNG
  url: https://www.tng-project.org
  note: A public simulation project that tracks chemical enrichment, a useful reference for the model choices.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Stars make heavy elements and return them to the gas in their winds and when they die. Different stars return different mixes. Massive stars return mostly oxygen, while slower stars return more iron and nitrogen. The timing of these returns sets the chemistry that later stars inherit.

Simulations use yield tables that give the return for each stellar population, and a delay between formation and return. The tables come from stellar models and have large uncertainties. Matching the observed abundances can hide errors, because a wrong yield in one element can be offset by a wrong delay in another.

The ask: an enrichment model that matches observed abundance ratios and the gas metallicity relation, with the uncertain inputs listed and their effects shown.

## Why it matters

Galaxy chemistry tests how star formation and gas flow work together. On day one, a team would run a set of galaxies with this model and compare their element ratios with public stellar abundance data.

## The benchmark

Status: **needed**.

The targets are published, measured values from public stellar abundance measurements and a public compilation of galaxy gas metallicities. Test runs use seeds chosen after the model is frozen. The harness reports the abundance ratio offsets, the metallicity relation offset, and the enrichment step cost relative to hydrodynamics on one 64-core CPU node.

## What exists today

Enrichment models with yield tables are used in several large simulation projects. Their outputs are compared with stellar abundance data for a few elements. Uncertainties in yields and delays are large, and their combined effect is rarely shown in full. Many codes tune the model by eye, and the tuned choices are not always documented.

## Where to start

Begin with a published set of yield tables and a simple delay model. Run a set of galaxy boxes and measure the element ratios and the gas metallicity relation. Find which yields drive the offsets, and test a range of values within their stated uncertainties. Record the spread of outcomes so that the uncertainty is visible in the final result. Measure the cost of the enrichment step on one node.

## What counts

A solution meets the target when the abundance ratio, metallicity and cost lines are all met. Partial credit goes to a model that meets the metallicity line alone, or one that meets the abundance line for oxygen and iron only.
