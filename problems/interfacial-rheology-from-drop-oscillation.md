---
id: interfacial-rheology-from-drop-oscillation
title: Reading surface viscosity from a wobbling drop
short: A method that infers how stiff and sticky a liquid surface is by watching a drop change shape.
field: soft-matter
tags:
- interfacial-rheology
- drop-oscillation
- inverse-problem
- surfactant
- surface-viscosity
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Formulators could characterise a new surfactant in a day, from one drop-shape test, instead of running a long series of separate tests.
target:
- metric: Recovered surface elasticity and surface viscosity on 50 synthetic drops with known values, relative error
  goal: ≤ 10 % for both
- metric: Fitted values against a trusted boundary-integral forward solver on 30 fresh synthetic cases
  goal: Within 5 % in every case
- metric: Time to fit one drop-shape record of 500 frames, one laptop CPU
  goal: ≤ 60 s
compute: A laptop CPU is enough. Each fit runs a forward model many times, so the cost is a few hundred forward solves per record.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A drop of liquid in another liquid can be made to wobble by a small pulse. How fast the wobble dies away, and how the shape changes, depends on the tension and the stiffness of the surface. Surfactants on the drop surface can make it stiffer or more sticky, and these two properties matter for foams, emulsions and coatings.

To get them, one fits a model of the drop shape to the measured oscillation. The model has two surface properties as unknowns, and the fit is an inverse problem. Such problems can be ill-conditioned: two different pairs of values can give nearly the same shape. Noise in the measurement makes this worse, and the forward model must be fast enough to run many times.

The ask is a fitting tool that reads a drop-shape record and returns the surface elasticity and surface viscosity, with an uncertainty range. It should recover known values on synthetic drops, agree with a trusted forward solver, and flag cases where the two properties cannot be separated.

## Why it matters

Surfactant suppliers and coating chemists would use it on day one to compare candidate surfactants by surface stiffness and stickiness, and to choose the one most likely to stabilise a foam or emulsion.

## The benchmark

Status: **needed**.

The main check uses 50 synthetic drops with known surface properties, plus noise at a stated level, generated after the fitting code is frozen. The forward model is checked against a trusted boundary-integral solver on 30 fresh cases. The harness reports the recovered-value errors, the agreement with the reference forward solver, and the fit time on the reference laptop. Cases where the two properties are not separable are counted and reported.

## What exists today

Commercial drop-shape instruments fit simple oscillation models, usually with fixed assumptions about the surface. Academic codes can handle more complicated surface laws but are rarely shared. Few open tools fit surface viscosity and elasticity together, with uncertainty and a check for non-identifiable cases.

## Where to start

Write a forward model for a small-amplitude oscillating drop with surface elasticity and surface viscosity, using a linearised boundary-integral or spectral method. Test it against the known analytic result for an inviscid drop. Fit with a least-squares method that reports the covariance matrix, and check the covariance on the synthetic set. Use the reference forward solver only to validate the fitted values.

## What counts

A tool that meets all three lines earns full credit. Partial credit goes to a correct fit for surface elasticity alone, or to a tool that recovers both values on clean data but misses the noise test.
