---
id: water-vapour-continuum-model
title: Water vapour absorption in the far infrared
short: A model of the weak, broad absorption by water vapour in the far infrared, which traps much of the heat leaving the planet in humid air.
field: climate
tags:
- water vapour
- continuum absorption
- infrared
- spectroscopy
- greenhouse effect
difficulty: 42
benchmark: needed
status: open
reviewed: false
unlocks: Models could place the heat trapped by humid air with better accuracy, which matters most in warm, wet regions and in a warmer world.
target:
- metric: Continuum absorption coefficient across the far infrared, against laboratory spectra on hidden temperatures and pressures (relative error)
  goal: ≤ 5 %
- metric: Clear-sky longwave flux at the surface in a tropical profile, against a line-by-line reference (absolute error)
  goal: ≤ 1 W/m²
- metric: Cost per evaluation of the continuum on a 60-layer column, one 64-core CPU node
  goal: ≤ 1 ms
compute: Small for the fit, CPU-days for line-by-line references. Laboratory spectra are already available in public databases.
starting_points:
- name: HITRAN
  url: https://hitran.org
  note: The standard public database of molecular spectra, the source of the line data.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Water vapour absorbs infrared light in two ways. Sharp lines come from the vibration and rotation of individual molecules, and they are well known. Between the lines, there is a weak, broad absorption called the continuum. The continuum is poorly understood, and it matters most in warm, humid air where the water vapour is abundant.

Models use simple formulas for the continuum, fitted to a limited set of laboratory measurements. Different fits disagree noticeably in humid conditions. The continuum is a large part of the greenhouse effect in the tropics, so the error affects the model's warming and its response to humidity.

This problem asks for a continuum model that matches laboratory spectra across temperatures and pressures, and that gives the right clear-sky longwave flux in humid profiles.

## Why it matters

Radiation developers and climate scientists would use it on day one to test how well their models trap heat in humid air. The result also matters for studies of how the greenhouse effect changes with warming.

## The benchmark

Status: **needed**.

The reference is laboratory measurements of the water vapour continuum across a range of temperatures and pressures, plus line-by-line calculations for a set of profiles. Some laboratory conditions are held back, and the benchmark keepers generate a hidden set of profiles after the model is frozen. The harness reports the continuum error on held-out laboratory conditions, the flux error on the hidden profiles and the cost on one 64-core CPU node.

## What exists today

The water vapour continuum is represented in most radiation codes by empirical fits to laboratory data. These fits agree in many conditions but differ in the wings of the spectrum and at high temperatures. Line-by-line codes can compute the lines accurately, but the continuum still limits the flux accuracy in humid air.

## Where to start

Gather laboratory continuum data from the published studies and check them for consistency. Fit a model with a physically motivated temperature dependence, such as a dimer or a power law in temperature, then compare it with the standard fit. Compute the clear-sky flux with a line-by-line code for a set of humid profiles. Test on held-back laboratory conditions.

## What counts

Meets the target if all three lines pass on hidden conditions. Partial credit for a model that passes the continuum line over the lab range, or one that is accurate for the tropics but not for drier air.
