---
id: langmuir-mixing-surface-layer
title: Waves and currents mixing the ocean surface
short: A scheme for the extra mixing that surface waves and wind-driven currents cause in the top few tens of metres of the ocean.
field: climate
tags:
- langmuir turbulence
- mixed layer
- ocean surface
- wave-driven mixing
- parameterization
difficulty: 66
benchmark: needed
status: open
reviewed: false
unlocks: Ocean models could get the depth of the mixed layer, and so the sea surface temperature response to storms, closer to observations.
target:
- metric: Mixed layer depth after a wind event, against large-eddy simulation reference profiles on hidden cases (RMS error)
  goal: ≤ 5 m
- metric: Surface temperature response to a storm in a one-dimensional test, against observations on hidden events (RMS error)
  goal: ≤ 0.2 K
- metric: Cost per column compared with the standard boundary layer scheme, one 64-core CPU node
  goal: ≤ 1.2 times the standard cost
compute: A few GPU-weeks for large-eddy references. One-dimensional tests run on a laptop.
starting_points:
- name: GOTM
  url: https://gotm.net
  note: A one-dimensional ocean mixing model with a range of surface mixing schemes, for testing.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Wind blowing over the sea sets up waves, and the waves set up slow currents that line up with the wind. These Langmuir circulations stir the top layer of the ocean. The stirring can deepen the mixed layer far more than the wind alone would, and it changes the sea surface temperature.

Ocean models often leave out the effect of waves, or add it as a simple term. The result is a mixed layer that is too shallow, and a sea surface that warms too much after storms. This matters for forecasts of hurricane intensity and for the sea surface temperature in climate runs.

This problem asks for a surface mixing scheme that includes the effect of Langmuir circulations. It should match large-eddy references on hidden cases, reproduce storm responses in observations and cost about the same as standard schemes.

## Why it matters

Ocean forecasters and coupled climate and hurricane modellers would use it on day one. Getting the sea surface cooling right after a storm matters for the storm's future strength.

## The benchmark

Status: **needed**.

The reference is large-eddy simulations of the ocean surface layer under a range of winds, waves and stratifications, and observed sea surface temperature responses to storms. A hidden set of events is kept back by the benchmark keepers, and the scheme is frozen before they are run. The harness reports the mixed layer error on the hidden simulations, the storm response error on the hidden events and the cost on one 64-core CPU node.

## What exists today

Several schemes add Langmuir mixing to standard boundary layer models, and they improve the mixed layer in many tests. They depend on the wave field, which is often poorly known in models. The effects of waves and swell are not well represented, and results differ between schemes.

## Where to start

Run large-eddy simulations of the surface layer for a set of wind and wave conditions. Measure the mixed layer depth and the enhancement from Langmuir cells. Add a Langmuir velocity term to a standard boundary layer scheme and tune it on the training cases. Test it on storm events in a one-dimensional model, and check that the heat budget closes.

## What counts

Meets the target if all three lines pass on hidden cases and events. Partial credit for a scheme that passes the mixed layer line for one wind regime, or one that gets the storm response right but not the mixed layer depth.
