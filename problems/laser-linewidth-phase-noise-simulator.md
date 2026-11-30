---
id: laser-linewidth-phase-noise-simulator
title: A simulator for laser linewidth and phase noise
short: A model that predicts how pure the colour of a laser is, by tracking the small random jitters in its light over time.
field: photonics
tags:
- laser-linewidth
- phase-noise
- quantum-noise
- coherence
- simulation
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Coherent communication and sensing engineers could predict the linewidth of a new laser design and decide whether it meets their needs before ordering parts.
target:
- metric: Linewidth at a set of drive currents, against measured linewidths for published semiconductor and fibre lasers
  goal: Within 20 % of the measured value
- metric: Phase noise spectrum from 10 kHz to 10 MHz, against measured data for the same lasers
  goal: Within 3 dB across the band
- metric: Wall time for 10⁶ time steps of a single laser, one laptop CPU
  goal: ≤ 1 min
compute: A laptop CPU per laser. The Langevin-type noise models need many random time steps, which is the main cost.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Every laser has a small amount of random noise from spontaneous emission, which adds tiny jitters to the phase of its light. Together these jitters set the linewidth, which is the spread of colour. A narrow linewidth is needed for coherent optical communication, precise sensing and some atomic clocks.

The usual formulas give a good rough value for the linewidth, but they do not show the full noise spectrum, the effect of feedback from reflections, or the changes that come with high current. Time-domain Langevin models can show these effects, but they are easy to get wrong, because the noise terms must match the physics of the gain.

The ask is an open simulator that tracks the field, carriers and noise in time, checks the linewidth and phase noise against measurements of several published lasers, and reports the noise spectrum for a given design. It should be cheap enough for a designer to run many variants.

## Why it matters

Coherent optics engineers and laser designers would use it on day one. They would change the cavity length, the output coupling or the feedback, and see how the linewidth and noise change. This guides the choice of laser for a coherent link or a sensing system.

## The benchmark

Status: **needed**.

Reference data are measured linewidths and phase noise spectra for several published semiconductor and fibre lasers that report their cavity and gain parameters. A set of lasers kept as a hidden set by the benchmark keepers, with parameters not released to developers, tests whether the model generalizes. Analytic Schawlow-Townes linewidths serve as an exact check in the simple limit. The harness compares linewidth and noise with the measurements, and times a run on a reference laptop CPU.

## What exists today

Analytic linewidth formulas are widely used and correct in their limits, but they do not give full spectra. Commercial laser tools and research codes solve Langevin equations for specific lasers. Open codes that are checked against several published devices are less common. The gap is an open model that covers feedback and high-current behaviour and reports its own noise terms.

## Where to start

Begin with a single-mode rate-equation model of a semiconductor laser, with spontaneous emission noise added as a random force. Check the linewidth above threshold against the Schawlow-Townes formula. Then add the linewidth enhancement factor and compare with one measured laser. Add optical feedback from a reflector and examine the noise spectrum. Keep the parameters of each laser in an input file with its source.

## What counts

Meeting the target needs the linewidth match, the phase noise match and the speed together. Partial credit goes to a model that matches the analytic linewidth in the simple limit, and to one that matches the measured linewidth of one published laser.
