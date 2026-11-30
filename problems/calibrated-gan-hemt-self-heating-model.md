---
id: calibrated-gan-hemt-self-heating-model
title: Calibrated self-heating model for GaN transistors
short: A model that predicts how hot the channel of a GaN power transistor gets while it runs, from its layout and power.
field: electronics
tags:
- gan
- self-heating
- power devices
- thermal model
- calibration
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Power electronics teams could set safe operating limits for GaN devices at the design stage, rather than measuring each batch.
target:
- metric: Peak channel temperature rise, held-out devices vs measured infrared or thermoreflectance maps; error
  goal: ≤ 8 %
- metric: Transient self-heating response vs measured pulsed data, error at 1 µs and at 1 ms
  goal: ≤ 10 %
- metric: Wall time for a full device transient, one 16-core CPU node
  goal: ≤ 1 min
compute: One CPU node for the solve. The main requirement is calibration data, which must come from public measurements.
starting_points:
- name: FEniCS
  url: https://fenicsproject.org
  note: Open finite-element framework for building the heat model.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Gallium nitride transistors switch power fast and carry high currents in very small areas. The hottest point is in the channel, a few hundred nanometres from the surface. Heat from that point flows through the GaN layer, a substrate and the packaging, and the temperature there limits how hard the device can be run.

Heat in GaN is partly carried by phonons with a broad range of mean free paths, so simple models can misjudge the peak. Full phonon solvers are accurate but slow. Measurements exist, but they must be matched carefully to avoid fitting errors.

The task is an open self-heating model, calibrated on public measured maps and transient data. It should predict the channel temperature for new device layouts and power waveforms within a stated error.

## Why it matters

Power device engineers would use it to set safe operating points and to choose layouts that meet thermal limits in converters and chargers. On day one a design team could compare several finger and substrate layouts before fabrication.

## The benchmark

Status: **needed**.

Calibration uses published infrared or thermoreflectance measurements of GaN transistors, taken from the literature and listed with their sources. Held-out devices, with geometries not used in calibration, test the model. The reference for transient response is measured pulsed data on the same devices. Speed is timed on one 16-core CPU node. Each result lists the device geometry and the calibration set used.

## What exists today

Commercial and research thermal tools model GaN devices, and phonon-based studies exist, but most are closed or only partly documented. Open models are often simple resistance networks that are fast but miss layout effects at small scales. Simple models are common and useful; an open model checked on held-out devices is rare.

## Where to start

Start with a single-finger device and the simplest thermal resistance model, and fit it to one measured map. Test on a second device before making any change. Add the layout-dependent term for multi-finger devices next. Use the transient data to fix the heat capacity and time constants. Report the fitted values and their uncertainty. Keep the calibration devices and the held-out devices separate.

## What counts

A solution meets the target when held-out peak temperatures and transient times match within the error limits and the run finishes in time. Partial credit for a single-device fit and for a model that works on multi-finger layouts within a wider error.
