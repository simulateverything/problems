---
id: stellar-weak-rate-tables
title: Stellar weak-interaction rate tables for neutron-rich nuclei
short: A table of how fast neutron-rich nuclei change by beta decay and electron capture in hot, dense stars, including excited states.
field: nuclear
tags:
- weak-rates
- beta-decay
- electron-capture
- stellar
- nucleosynthesis
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Collapse and merger models could use weak rates for many more nuclei than are currently tabulated, with the effect of temperature on the excited states included.
target:
- metric: Electron capture rates vs measured or reference values for 15 benchmark nuclei at stellar conditions, mean error in log10 of rate
  goal: ≤ 0.3 dex
- metric: Beta decay rates vs reference values for the same nuclei under laboratory conditions, mean error in log10 of rate
  goal: ≤ 0.2 dex
- metric: Wall time for a table of 3000 nuclei on 30 temperatures and 20 densities, one 64-core CPU node
  goal: ≤ 24 h
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: Thousands of nuclei, each with a level scheme and a Gamow-Teller strength distribution, averaged over a grid of temperatures and densities. Days on a CPU node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a hot, dense star, electrons are captured by nuclei, and neutron-rich nuclei beta-decay in the other direction. These weak rates set the ratio of protons to neutrons, which controls how much neutron-rich matter a collapsing star or merger can make. At high temperature, nuclei sit in excited states that change the rates, and the rates change with the density of electrons. Many nuclei have no measured rates under these conditions. The ask is an open table covering many neutron-rich nuclei, with the thermal population of excited states included, and tested against reference rates where those exist.

## Why it matters

Core-collapse and merger modellers need weak rates to set the electron fraction of the matter they simulate. On day one, a modeller loads the table into a collapse model and gets electron capture rates for the nuclei in the hot, dense layers.

## The benchmark

Status: **needed**.

Reference values come from measured beta decay half-lives and from published electron capture rates at stellar conditions for a set of nuclei. Fifteen nuclei form a blind, held-out set kept by benchmark keepers, with reference rates the author does not see. The harness compares rates on that set and times the table build on one 64-core CPU node with a fixed grid.

## What exists today

Large tables of weak rates have been published for stellar models, and they include many nuclei with temperature and density dependence. Their accuracy is poor for nuclei with few measured levels. Tables differ between sources by amounts that matter for the electron fraction, and few are open, versioned tools that users can rebuild.

## Where to start

Begin with one element group, such as the iron-group nuclei, where level schemes are known. Compute the thermal population of excited states at one temperature and density, and check the rates against published values. Add the Gamow-Teller strength from a standard model and compare its sum to the measured value. Then extend the grid and the nucleus list. Publish the inputs so that a user can rebuild the table with a new level scheme.

## What counts

Meeting the target means passing all four lines on the blind set. Partial credit goes to a rebuildable table for one element group that meets the electron capture line.
