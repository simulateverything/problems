---
id: primary-atomization-model-for-injector-sprays
title: Spray breakup model that predicts droplet sizes from an injector
short: A model that predicts the size of the droplets an injector makes, so engine designers can see how the fuel will mix and burn.
field: fluids
tags:
- spray
- fuel-injection
- atomization
- droplets
- engines
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Engine teams could compare injector nozzle designs in simulation for how well they mix fuel, before ordering hardware.
target:
- metric: Sauter mean droplet diameter error vs published spray measurements, held-out nozzle and injection pressure
  goal: ≤ 20%
- metric: Liquid penetration length error vs published measurements, held-out injection conditions
  goal: ≤ 15%
- metric: Wall time for one 10 ms injection event, one 32-core CPU node
  goal: ≤ 6 h
compute: Development needs a few hundred spray simulations on a small cluster. Reference data come from published measurements.
starting_points:
- name: OpenFOAM
  url: https://openfoam.org
  note: Open CFD toolbox with Lagrangian spray models in which a breakup model can be tested.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A fuel injector pushes liquid fuel through a small nozzle, and the liquid breaks into droplets. The droplet size and spread decide how well fuel evaporates and mixes with air before it burns. Simulating the breakup directly means resolving the liquid surface at scales far smaller than the nozzle, which is too costly for a whole engine. Engineers instead use breakup models that describe the liquid core and the droplets shed from it. These models rely on tuned constants.

The problem asks for a breakup model with physically grounded terms, which predicts droplet size and penetration on injector conditions it was not fitted to.

## Why it matters

Diesel and gasoline engine designers, and injector manufacturers. On day one they would compare nozzle geometries and injection pressures in simulation, and choose which to build and test on a spray rig.

## The benchmark

Status: **needed**.

Reference data come from published spray measurements of droplet size and liquid penetration on injector test rigs, and from a high-resolution breakup simulation for selected nozzles. Held-out part: nozzle geometries and injection pressures not used for fitting, chosen and frozen before testing. Reference hardware is a 32-core CPU node for the injection case. The harness reports droplet size and penetration errors on the held-out data and the run time.

## What exists today

Standard spray models in engine codes, such as Lagrangian droplet models with breakup correlations, are used in industry and are reasonable for penetration. Droplet size predictions depend strongly on constants tuned per nozzle, and they transfer poorly. Physically based primary breakup models exist, but they are often too costly to run at full engine scale.

## Where to start

Begin with a single round nozzle at one pressure, with published penetration and droplet size data. Run a standard Lagrangian spray model with a breakup correlation and see how well it matches. Then replace the most sensitive constant with a term tied to the liquid jet Weber number, and check whether the fit holds at another pressure. Test a different nozzle diameter. Keep a record of which parameters changed and why, so the model stays physically grounded.

## What counts

Meeting all three targets earns full credit. A model that matches penetration and droplet size within the targets on one held-out nozzle earns partial credit.
