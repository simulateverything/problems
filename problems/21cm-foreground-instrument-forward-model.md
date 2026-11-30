---
id: 21cm-foreground-instrument-forward-model
title: Forward model of foregrounds and instrument effects for 21-cm data
short: A simulator that turns a sky model into the measurements a radio array would record, including the bright foregrounds that hide the signal.
field: cosmology
tags:
- 21-cm
- foregrounds
- radio-interferometry
- forward-model
- instrument
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Analysts could test foreground removal and instrument calibration on realistic simulated data, which is needed before the faint signal can be trusted.
target:
- metric: Recovery of the input 21-cm power spectrum after foreground removal, max relative bias for 0.1 ≤ k ≤ 1 Mpc⁻¹, 50 simulated observations
  goal: ≤ 5%
- metric: Wall time to simulate one night of observations for an array of 500 antennas, one 64-core CPU node
  goal: ≤ 4 h
- metric: Foreground leakage into the signal window, measured as the ratio of residual foreground power to the 21-cm power, against the input model, 50 simulated observations
  goal: ≤ 0.1
compute: CPU or GPU time for simulating visibilities, plus sky models from public catalogs. A few months of work for a strong team.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

21-cm experiments measure the faint radio glow of neutral hydrogen against a sky dominated by bright foregrounds, such as Galactic synchrotron emission and radio galaxies. Foregrounds are hundreds of times brighter than the signal, and the instrument itself adds effects, such as gain errors, that can mix them with the signal.

Foreground removal relies on the foregrounds being smooth in frequency, while the signal is not. Any mismatch between the instrument model and reality leaks foreground power into the signal window. Checking this needs a simulator that produces what the array would record, from a sky model plus realistic instrument effects.

The problem asks for a forward model that turns a sky and a 21-cm signal into simulated visibilities, with realistic foregrounds and instrument effects, and that lets foreground removal be tested against a known input.

## Why it matters

Radio cosmology teams would use it on day one. They can test their foreground removal and calibration on simulated nights, and find out which instrument errors cause bias before the telescope data are in hand.

## The benchmark

Status: **needed**.

Sky models come from public radio catalogs and simulated foreground maps, fixed before freezing. The instrument layout is the design of an array of 500 antennas, with a held-out set of instrument configurations chosen by the benchmark keepers after freezing. The harness recovers the input 21-cm power spectrum after foreground removal over 50 simulated observations, and measures foreground leakage. Timing is measured on one 64-core CPU node for one night of observations.

## What exists today

Simulators for interferometric observations exist and are used by radio teams for instrument studies. Foreground removal methods are tested on simulated data, but usually for a fixed sky model and a fixed instrument setup. A general forward model with a validated leakage level across instrument configurations is not yet standard.

## Where to start

Start with a single frequency channel and a simple sky, and simulate the visibilities for a small array. Add the smooth foreground model and a 21-cm signal, and apply a standard foreground removal. Measure the leakage against the input signal. Then add the instrument effects one at a time, and find which ones raise the leakage.

## What counts

Meets the target if all three lines pass on the held-out configurations. Partial credit for the signal recovery met for one instrument design, or for the observing time line met with leakage checked on a simple sky only.
