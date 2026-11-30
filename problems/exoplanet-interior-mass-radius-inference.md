---
id: exoplanet-interior-mass-radius-inference
title: Interior inference for exoplanets from mass and radius
short: A tool that estimates what an exoplanet is made of inside, from how heavy and how wide it is.
field: earth
tags:
- exoplanets
- mass-radius
- equation-of-state
- bayesian
- interior-structure
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Survey teams could give every newly measured planet a set of likely interior compositions, with error bars, on the day its mass and radius are published.
target:
- metric: Predicted bulk iron fraction vs. known compositions in synthetic planets with measurement noise, mean absolute error
  goal: ≤ 0.05
- metric: Radius predicted from mass and composition vs. a full structure solver, for planets from 0.5 to 10 Earth masses, relative error
  goal: ≤ 2 %
- metric: Time to produce the full posterior for one planet, one laptop CPU core
  goal: ≤ 5 min
compute: Structure models are one-dimensional and cheap. Most of the time goes to sampling and to the equation-of-state tables.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When astronomers measure the mass and radius of a planet outside the Solar System, they learn its average density. That single pair of numbers fits many different interiors. A planet can be mostly rock, mostly iron, or have a thick layer of water or gas. Working out the most likely mix is the interior problem.

Standard tools solve for the layered structure of a planet, using equations of state for each material. The inputs, such as the high-pressure properties of rock and ice, are uncertain, and the map from mass and radius to composition is not one-to-one. The result is often a wide range of possible compositions that is hard to communicate.

The ask is a fast, open inference tool that takes mass and radius, with their errors, and returns a posterior over composition and layer structure. It must recover known compositions in synthetic tests and agree with a full structure solver.

## Why it matters

Astronomers studying planet formation and planetary scientists use the posterior to decide which newly measured planets are likely rocky and which are water-rich. On day one they would sort a new catalogue by likely composition, and choose targets for follow-up observations.

## The benchmark

Status: **needed**.

Synthetic planets are generated from a full structure solver, with known composition and realistic mass and radius errors. A set is held back from the developer. The harness runs the inference on each case and reports the error in iron fraction and the calibration of the credible intervals. A second check compares predicted radii with a full structure solver on fresh inputs. Speed is measured on one laptop CPU core.

## What exists today

Simple mass-radius relations and one-dimensional structure codes are widely used, and several Bayesian frameworks have been built on them. They work reasonably for small rocky planets with well-known material models. The high-pressure material inputs for water-rich and gas-rich planets are uncertain. Few studies have tested how well the posteriors are calibrated on synthetic planets.

## Where to start

Start with a simple two-layer model, an iron core and a silicate mantle, and sample its composition given a mass and radius with error. Check it against a full structure solver on a grid. Add a water layer, then test calibration on synthetic planets. Publish the equation-of-state tables and their version, so results can be reproduced.

## What counts

The target is met when the solver passes the accuracy, radius and runtime lines on the held-back set. Partial credit goes to the two-layer model meeting the radius line, and to a calibrated posterior for rocky planets only.
