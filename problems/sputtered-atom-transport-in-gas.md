---
id: sputtered-atom-transport-in-gas
title: Fast model of sputtered atom flight through the process gas
short: A quick model of how atoms knocked off a target travel through argon gas to reach the substrate, losing energy and changing direction on the way.
field: materials
tags:
- sputtering
- plasma
- transport
- monte-carlo
- thin-films
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Chamber designers could place targets and substrates to get even coatings, and see how gas pressure changes the energy of atoms that arrive.
target:
- metric: Mean arrival energy at the substrate, against a full Monte Carlo transport reference on the same geometry
  goal: Within 10 %
- metric: Deposition flux profile across a 300 mm substrate, against measured thickness maps
  goal: Shape error ≤ 5 % of peak
- metric: Wall time for 10⁶ sputtered atoms through a full chamber, one 16-core CPU node
  goal: ≤ 2 minutes
compute: A workstation is enough. Most of the work is a Monte Carlo over atoms, with collision rules and gas density as inputs.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In magnetron sputtering, ions from a plasma hit a target and knock off atoms. Those atoms fly through argon gas, collide with it, and slow down before they land on the substrate. Their energy and direction at arrival set how dense and how well-bonded the film is, and the flux pattern sets its thickness across the wafer.

Full transport codes model each collision and can be accurate, but a whole chamber with a tilted target and a rotating wafer is slow to run many times. Designers need answers in minutes so that they can compare layouts and pressures.

The ask is a fast transport model that takes the chamber geometry, gas pressure and target material, and returns the energy and flux at the substrate. It must agree with full transport calculations on a fixed geometry and with measured thickness maps on real chambers.

## Why it matters

Sputtering equipment designers and film process engineers would use it on day one. They would test a target tilt or a gas pressure in software, then pick a setting that gives even thickness and the energy they need for a dense film.

## The benchmark

Status: **needed**.

Reference data are full Monte Carlo transport runs on a fixed set of geometries, generated with an established transport code, and measured thickness maps from published sputtering papers. The benchmark keepers hold back two held-out chamber geometries that are not released.

The harness reports the arrival energy error, the flux shape error and the run time on one 16-core CPU node.

## What exists today

Binary collision Monte Carlo codes are widely used to follow single atoms through a gas and a solid, and they are accurate for the physics. They are slow for a whole chamber and are usually run one geometry at a time. Simple cosine-law flux models are quick but ignore gas scattering, so they miss the energy and shape changes at higher pressure.

## Where to start

Start with a single-target geometry and a fixed argon pressure. Sample sputtered atoms from a known energy and angle distribution, then use a reduced transport model for their path, such as a few-collision approximation calibrated to a full Monte Carlo run. Check the energy distribution first, then the flux profile. Add the rotating substrate last, because it changes the averaging but not the physics.

## What counts

Meeting the target needs the energy agreement, the flux profile and the run time together. Partial results are a correct energy distribution on one geometry, and a flux profile that matches thickness maps at one pressure.
