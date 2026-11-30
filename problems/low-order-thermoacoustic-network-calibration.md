---
id: low-order-thermoacoustic-network-calibration
title: Calibrated network model that predicts combustion instability
short: A fast model that tells engineers whether a gas turbine combustor will start to oscillate dangerously, calibrated against detailed simulations and rig tests.
field: fluids
tags:
- thermoacoustics
- combustion-instability
- gas-turbines
- reduced-order
- acoustics
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Designers could screen many combustor layouts for instability in minutes, and run expensive simulations only on the few designs that pass.
target:
- metric: Frequency of the unstable mode vs measured rig data, held-out combustor design
  goal: ≤ 5% error
- metric: Stable or unstable call vs measured rig data, held-out designs and operating points
  goal: correct for ≥ 90% of cases
- metric: Wall time for one stability map of 100 operating points, one laptop CPU
  goal: ≤ 10 min
compute: A laptop for the network model. Calibration needs a few high-fidelity runs or measured flame response data.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A gas turbine combustor is a loud acoustic system. Heat release from the flame couples with the sound waves in the chamber. If the coupling is right, pressure oscillations grow, causing vibration and damage. Engineers need to know which designs are safe, but the detailed simulations needed to check this are too slow to explore many designs.

Network models treat the combustor as a set of connected acoustic elements with a flame response, and they are fast. Their weakness is the flame response, which has to be supplied as input. The problem asks for a network model whose flame response is calibrated from detailed simulations, and which predicts which designs oscillate on geometries it has not been fitted to.

## Why it matters

Gas turbine combustor designers and the teams that run engine test rigs. On day one they would screen burner and liner layouts for instability, then choose which designs to test on the rig.

## The benchmark

Status: **needed**.

Reference data come from measured pressure oscillation frequencies on published combustor test rigs, and from a detailed LES of one geometry. Held-out part: combustor designs and operating points not used for calibration, chosen and frozen before tuning. Reference hardware is a laptop CPU for the network runs. The harness reports the frequency error for the unstable mode and the fraction of designs where the stable or unstable call is correct.

## What exists today

Network and low-order acoustic models are used in industry for early design, and they match several rig tests when the flame response is known. The flame response is usually taken from measurement or from a single simulation, and it may not transfer to new designs. Open, shared workflows for this calibration are scarce.

## Where to start

Begin with a simple two-element model, such as a duct with a flame and a damping element, and find its acoustic modes from the network matrix. Compare against a published rig case with a known unstable frequency. Add a flame transfer function fitted from an LES or from measured data, and check that the predicted frequency matches. Then fit the flame response on one set of operating points and test on another. Automate the stability map over a grid of operating points.

## What counts

Meeting all three targets earns full credit. A model that gets frequency within 5% on one held-out rig and classifies stability correctly for most of its cases earns partial credit.
