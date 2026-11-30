---
id: traveling-wave-edge-emitting-laser-model
title: A traveling-wave model for edge-emitting semiconductor lasers
short: A model of the light inside a chip laser along its length, used to predict how much power it gives and how that power changes with current and heat.
field: photonics
tags:
- semiconductor-laser
- traveling-wave
- laser-diode
- gain
- device-design
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Chip laser makers could predict output power and spectrum for a new layout, cutting the number of wafer runs needed to reach a target.
target:
- metric: Light-current curve (output power against drive current), against measured curves from a published laser of the same type
  goal: Within 5 % of the measured power over the working range
- metric: Lasing wavelength against the measured peak in the spectrum of the same device
  goal: Within 0.5 nm
- metric: Wall time for one light-current sweep of 50 current points, one 16-core CPU node
  goal: ≤ 10 min
compute: A multi-core CPU node per device. Each sweep solves a coupled set of equations along the cavity for many drive currents.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A semiconductor laser is a small chip that turns electric current into light. Light travels back and forth along a strip of semiconductor and gains energy from the current as it moves. The power, colour and spectrum depend on the length of the strip, the mirrors at each end, and how the gain responds to carriers and heat.

Simple rate-equation models treat the whole device as one lump. They miss how the light and the carriers change from one end of the strip to the other. Models along the length exist in research codes and commercial tools, but few open tools are checked against a range of measured devices. This makes it hard to design new lasers without many test runs.

The ask is an open model that treats the light and carrier density along the cavity, checks them against measured light-current curves and spectra for several device types, and runs a sweep in minutes. It should show how a change in mirror or strip design moves the output.

## Why it matters

Chip laser designers and optical link engineers would use it on day one. They would change the strip length, a mirror reflectivity or the doping, and see how the power and colour shift. They would then pick a layout for a wafer run.

## The benchmark

Status: **needed**.

Reference data are published light-current curves and spectra for several edge-emitting lasers, taken only from papers that report full device geometry and material parameters. A set of devices kept as a hidden set by the benchmark keepers, with parameters not released to developers, is tested for power and wavelength. The harness compares each curve and spectrum with the measurement and times one sweep on a reference CPU node.

## What exists today

Commercial laser design software and several research codes solve the traveling-wave equations for edge-emitting lasers. Their results usually match measured curves for common designs, but the tools are costly, or their methods are not fully described. Open work covers parts of the problem, but few complete models are published with checks against several devices.

## Where to start

Start with a one-dimensional traveling-wave model of a simple Fabry-Pérot laser: two mirrors, one gain section and a fixed carrier loss. Solve for the forward and backward fields and the carrier density with a standard iterative scheme. Check the threshold current and slope against one measured device. Then add gain compression, a thermal model and a second device. Keep the device description in an input file so that other geometries can be tested without code changes.

## What counts

Meeting the target needs the power curve, the wavelength match and the speed line together. Partial credit goes to a model that reproduces the threshold and slope of one measured device, and to a sweep that matches one measured spectrum.
