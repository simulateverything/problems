---
id: doped-gain-medium-rate-model
title: A rate-equation model for rare-earth doped gain media
short: A model of how light is amplified in a glass fibre or rod doped with rare-earth ions, used to predict laser output under different pump levels.
field: photonics
tags:
- gain-medium
- rate-equations
- fibre-laser
- pump-absorption
- amplifier
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Laser builders could size a pump source and choose a dopant level for a target output power before buying parts or drawing fibres.
target:
- metric: Output power against measured slope efficiency for a set of published doped-fibre lasers, across the pump range
  goal: Within 5 % of the measured power
- metric: Pump absorption along the gain medium, against measured absorption spectra and the same dopant level
  goal: Within 3 % of the measured absorbed fraction
- metric: Wall time for one pump-power sweep of 100 points, one laptop CPU
  goal: ≤ 30 s
compute: A laptop CPU is enough for one medium. Each sweep solves a small set of coupled rate equations along the length.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A doped gain medium is a glass or crystal with a small amount of rare-earth ions. The ions absorb pump light and then release it at a longer wavelength, and fibre lasers and amplifiers depend on this process. How much power they give depends on how many ions are excited, how fast they relax, and how much pump light is absorbed along the length.

Rate-equation models describe this with a few coupled equations for the population at each energy level. They are simple and fast, and they work well for many designs. Their weak points are the input data, such as absorption and emission cross-sections, which often differ between papers, and effects such as heating and energy transfer between ions, which are hard to include.

The ask is an open model that solves the population dynamics along a doped fibre or rod, checks against measured power curves and absorption spectra for several published lasers, and reports which input data drive the result. It should flag which cross-sections need better measurement before the output can be trusted.

## Why it matters

Laser and fibre amplifier engineers would use it on day one. They would enter a dopant level, pump power and length, and get the expected output and pump absorption. They would use it to size the pump laser and pick the fibre length.

## The benchmark

Status: **needed**.

Reference data are measured power curves and absorption spectra from published doped-fibre and rod lasers that report their dopant level, length and cross-sections. A set of devices kept as a hidden set by the benchmark keepers, with parameters not released to developers, tests generalization. The harness compares output power and absorbed fraction with the measurements, and times one sweep on a reference laptop CPU.

## What exists today

Several commercial and academic codes solve rate equations for doped fibres and rods, and they match measured curves for common cases. Some open code covers the basic rate equations, but it often leaves out heating, and many published models do not state the cross-section data they used. This makes results hard to repeat. A checked open model with full input data is the gap.

## Where to start

Start with a two-level rate equation for a single-wavelength pump and signal in a short doped fibre. Solve for the population and power along the length with an iterative shooting method. Check the output against one published laser curve. Add a second pump wavelength and excited-state absorption. Put all cross-section data in one input file with its source, so that the choice of data is visible.

## What counts

Meeting the target needs the power match, the absorption match and the speed on a laptop CPU together. Partial credit goes to a model that reproduces the output of one published laser, and to an input file that records a source for every cross-section.
