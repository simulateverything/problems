---
id: rotating-star-angular-momentum-transport
title: Angular momentum transport in rotating stellar models
short: A model of how a star's inside spins, so that predicted core rotation matches what seismology measures.
field: astrophysics
tags:
- stellar-rotation
- angular-momentum
- asteroseismology
- transport
- mixing
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Stellar evolution codes could predict how fast cores spin in giants and massive stars, which sets how stars explode, how black hole spins form, and how elements are mixed.
target:
- metric: Core rotation rate of red giants vs asteroseismic measurements, 1–2 M☉ models
  goal: within 30%
- metric: Surface rotation of solar-type stars vs spin-down measurements over 1–4 Gyr
  goal: within 20%
- metric: Wall time for a 1 M☉ track to the base of the giant branch, one CPU core
  goal: ≤ 30 min
compute: Each evolution track takes a CPU core for under an hour. Calibrating the transport parameters needs a few hundred tracks, so a small cluster for a week.
starting_points:
- name: MESA documentation
  url: https://docs.mesastar.org
  note: Includes a rotating-star module, and the place where current transport prescriptions are implemented.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A star's core and envelope do not always spin at the same rate. Stars born spinning lose angular momentum at the surface, but the inside should slow down more slowly, because material and waves move spin from one layer to another. Asteroseismology now measures core rotation in red giants and finds it spins far more slowly than simple models predict. Something is transporting angular momentum that the standard models leave out. Candidates include magnetic fields, internal waves, and instabilities driven by the shear between layers. Each candidate can be written as a diffusion-like term inside a one-dimensional evolution code. The task is to find a transport prescription that matches the measured core rotation in red giants and the surface spin-down of Sun-like stars at once, without breaking other constraints such as surface abundances.

## Why it matters

Teams that model stellar populations, supernova progenitors and neutron star spins need realistic rotation in their stellar models. A spin-down prescription that passes both tests lets them run a population of rotating stars and trust the spin values it outputs.

## The benchmark

Status: **needed**.

Reference data come from published asteroseismic core-rotation measurements of red giants and from gyrochronology spin-down samples of open clusters. The rotating-star model is calibrated on a training subset of stars, and the test subset is chosen after the prescription is frozen. The harness reports core and surface rotation errors on the held-out stars, plus the change in surface abundances, which must stay within published limits.

## What exists today

One-dimensional codes with rotation and simple diffusive transport reproduce surface spin-down roughly but predict red giant cores that spin several times too fast. Recent prescriptions based on magnetic fields and internal waves reduce this gap, yet none has been shown to match both core and surface data across a full range of masses. Results depend strongly on the calibration choices.

## Where to start

Begin with a single 1 M☉ model and reproduce the known spin-down of the surface. Add one transport term at a time, such as magnetic torque, gravity-wave torque, or shear-driven diffusion, and record its effect on core spin at the base of the giant branch. Use a Bayesian or grid search for the coefficients, keeping every coefficient in a physically plausible range. Only then extend to other masses.

## What counts

Meeting the target means matching red giant core rotation to within 30% and surface spin-down to within 20%, with the abundance constraints still satisfied. Partial credit goes to a prescription that fits the surface spin-down alone, or one that fits core rotation for stars below 1.5 M☉.
