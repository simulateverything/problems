---
id: oled-stack-emission-viewing-angle
title: Optics of an OLED display stack and its viewing angle
short: A model of the thin layers in an OLED screen that predicts how bright each colour is and how the colour changes when you look from the side.
field: photonics
tags:
- oled
- display-optics
- viewing-angle
- thin-film
- colour
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Display designers could tune layer thicknesses for colour and brightness before building a test panel, and see the colour shift at wide viewing angles.
target:
- metric: Emission peak wavelength and spectral overlap at normal incidence, against measured spectra of a set of published OLED stacks
  goal: Peak within 3 nm; overlap ≥ 0.95
- metric: Colour shift (CIE u′v′) at 60 degrees from normal, against measured angular data
  goal: Within 0.01 u′v′ of the measured value
- metric: Wall time for a full angular sweep of one stack, one laptop CPU
  goal: ≤ 5 s
compute: A laptop CPU is enough for one stack. A design study scans many layer thicknesses, which is still cheap.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An OLED is a stack of thin organic and metal layers, each only tens to hundreds of nanometres thick. Light is made in a thin emitting layer, then reflected and absorbed by the other layers before it leaves. The thickness of each layer decides the colour, how bright the screen looks, and how the colour changes when a viewer looks from the side.

Designers usually pick stacks by trial and error with commercial optical software, then measure test panels. Simple formulas work for normal viewing but break down at high angles and for layers with strong absorption. The emission also depends on where light is made inside the stack, which is hard to predict.

The ask is an open model that solves the layer optics and the emitter position together, checks itself against measured spectra and colour shifts for several published stacks, and runs a full angular sweep quickly. It should suggest layer thicknesses that keep the colour stable across viewing angles.

## Why it matters

Display engineers and phone and TV panel designers would use it on day one. They would change one layer's thickness and see the colour and brightness at normal and side viewing. This cuts the number of test panels they need.

## The benchmark

Status: **needed**.

Reference data are measured emission spectra and angular colour data for several OLED stacks, taken from published papers that give full layer thicknesses and refractive indices. Stacks kept as a hidden set by the benchmark keepers, with thicknesses not released to developers, test whether the model generalizes. The harness compares spectra and colour shifts with these measurements and times an angular sweep on a reference laptop CPU.

## What exists today

Commercial optical design software handles multilayer stacks well and is widely used in display labs. Open transfer-matrix codes exist for stack reflection and can be combined with emitter models. Few open tools include the emitter position and the angular colour shift in one checked package, so each group tends to build its own.

## Where to start

Begin with a transfer-matrix model of a stack with no emitter, and check its reflection against a published stack. Add a dipole emitter in the emitting layer and average over its position and orientation. Compare the output spectrum with one measured OLED. Then add the angular sweep and the colour calculation. Finally, search thickness combinations that keep the colour stable from 0 to 60 degrees.

## What counts

Meeting the target needs the spectrum match, the colour-shift match and the speed on a laptop CPU together. Partial credit goes to a stack model that matches one measured reflection, and to an emitter model that matches one measured spectrum.
