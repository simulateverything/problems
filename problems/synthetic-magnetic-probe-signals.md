---
id: synthetic-magnetic-probe-signals
title: Synthetic magnetic probe signals from simulated plasmas
short: An open code that predicts what magnetic pickup coils around a tokamak would measure from a simulated plasma, including the effect of the vessel and coils.
field: plasma
tags:
- synthetic diagnostic
- magnetic probes
- eddy currents
- tokamak
- validation
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Equilibrium and instability models could be checked against the raw coil signals, rather than against a reconstruction built from them.
target:
- metric: Probe signals vs a full electromagnetic reference including vessel and coils, held-out equilibria
  goal: Within 3% of the signal amplitude
- metric: Time-dependent signal error during a fast current change vs the reference, benchmark discharges
  goal: Within 5%
- metric: Wall time for one discharge's signals, one 8-core CPU node
  goal: ≤ 10 min
compute: A full electromagnetic reference for one time-dependent discharge takes hours. The target code should produce signals for one discharge in minutes.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Magnetic pickup coils around a tokamak measure how the plasma current and shape change. The measured signal is not just the plasma field. Currents in the metal vessel and the coils also induce fields that the probes see, and these must be modelled before the plasma part can be compared.

A full electromagnetic calculation handles the vessel and the coils, but it is slow for a discharge with many time steps. Simplified treatments are fast, but they can misplace the vessel contribution, especially during fast changes.

This problem asks for an open code that predicts the magnetic probe signals from a simulated plasma, including the eddy currents in the vessel. It must match a full electromagnetic reference on held-out equilibria and fast transients, and produce a discharge in minutes.

## Why it matters

Equilibrium and control teams compare their models with the magnetic signals that the machine uses. On day one, a team would run the code on a simulated discharge and check whether the probe signals match the recorded ones after the vessel contribution is removed.

## The benchmark

Status: **needed**.

Reference data are probe signals from a full electromagnetic calculation on public machine geometries, with vessel and coil descriptions and the equilibria used. A held-out set of equilibria and transients is generated with a fixed seed after the code is frozen, and each one is checked against the full calculation on the same inputs.

The harness reports signal error, transient error and wall time on one 8-core CPU node.

## What exists today

Magnetic probe signals are routinely modelled for equilibrium studies, with simplified vessel models. Full electromagnetic treatments are available in some codes, and they are not always open. Honest status: the physics is established, but an open code that handles vessel eddy currents in fast transients and is checked on held-out cases is not common.

## Where to start

Set up a static calculation of the probe response to a known plasma current, with a simple vessel model. Add the time-dependent eddy currents, and check against an analytic decay on a simple shell. Then compare with the full reference on held-out equilibria. Report which transients need the full vessel model.

## What counts

A code that meets the signal and transient targets on held-out equilibria and transients, and runs a discharge in ten minutes on one node, meets the goal. Partial credit goes to a code that meets the static target only.
