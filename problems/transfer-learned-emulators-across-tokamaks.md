---
id: transfer-learned-emulators-across-tokamaks
title: Emulators that transfer between tokamaks with calibrated error
short: Trained emulators of plasma behaviour that carry over from one tokamak to another, with error bars that show when they can be trusted.
field: plasma
tags:
- transfer learning
- emulator
- tokamak
- uncertainty
- multi-device
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: A new tokamak could start with a working emulator on day one, instead of waiting years for its own training data.
target:
- metric: Prediction error on a new device with few shots, vs a reference model trained on the new device's full data
  goal: ≤ 1.5× the full-data error
- metric: Fraction of held-out predictions on a new device where the stated error bound holds
  goal: ≥ 95%
- metric: Wall time to adapt the emulator to a new device, one H100 GPU
  goal: ≤ 1 hour
compute: Pre-training uses data from several devices, which needs a few GPU-weeks. Adapting to a new device takes an hour on one GPU.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Each tokamak has its own geometry, heating systems and diagnostics, so an emulator trained on one device usually does not work on another. Each new machine then needs its own large set of training data, which takes years of operation.

Transfer learning can carry what is common across devices, such as basic transport behaviour, to a new machine. The risk is that the transfer quietly fails on features that differ between devices, and a user may not notice.

This problem asks for emulators pre-trained on several tokamaks that adapt to a new device from a few shots, with error bounds that show when the transfer holds. It must match the error of an emulator trained with the new device's full data, within a stated factor.

## Why it matters

New tokamak projects and smaller devices lack the data to train their own emulators. On day one, a team would adapt the emulator to its first few shots and see which operating points it can already predict, and which need more data.

## The benchmark

Status: **needed**.

Reference data are profile and scalar outputs from public discharges on several tokamaks, with each device's geometry and heating listed. Held-out devices are chosen with a fixed rule after the pre-training recipe is frozen, and the adapted emulator is checked against a reference model trained on the held-out device's full data.

The harness reports adaptation error, bound coverage and adaptation time on one H100 GPU.

## What exists today

Transfer learning across tokamaks has been tried in research settings, usually between two devices and with limited checks. Few studies report calibrated bounds on the new device. Honest status: the idea is promising and has been tested on pairs of devices, but a validated multi-device emulator with checked bounds is not established.

## Where to start

Collect discharge data from at least three public devices with a shared set of inputs and outputs. Pre-train a shared network with device embeddings, then fine-tune on a few shots from a held-out device. Add a conformal calibration on the held-out device to produce bounds. Report the bound coverage as the number of adaptation shots increases.

## What counts

An emulator that meets the error and coverage targets on the held-out devices and adapts in an hour on one H100 GPU meets the goal. Partial credit goes to an emulator that transfers to one held-out device with the coverage target.
