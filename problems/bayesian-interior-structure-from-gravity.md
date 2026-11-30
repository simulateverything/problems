---
id: bayesian-interior-structure-from-gravity
title: Bayesian interior models of moons from gravity data
short: A tool that infers the layers inside a moon or planet from how its gravity and spin behave.
field: earth
tags:
- inverse-problem
- bayesian-inference
- gravity
- planetary-interiors
- mcmc
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Mission teams could report a full set of interior-structure ranges for a new moon within a day of receiving gravity data, with honest uncertainties.
target:
- metric: Recovered core radius vs. the known radius in synthetic interiors with added noise, mean absolute error
  goal: ≤ 5 % of radius
- metric: Share of synthetic truths inside their 90 % credible intervals, on the hidden set
  goal: ≥ 85 %
- metric: Wall time for one full posterior, one 8-core laptop CPU
  goal: ≤ 30 min
compute: Forward models of gravity and spin for layered bodies are cheap, so an attempt runs on a laptop. Most of the time goes into sampling many layer configurations.
starting_points:
- name: SHTOOLS
  url: https://github.com/SHTOOLS/SHTOOLS
  note: Spherical-harmonic tools for handling gravity fields.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A spacecraft that flies past or orbits a moon measures its gravity field in detail. From how the moon's gravity and spin respond to the spacecraft and to tides, scientists try to work out the layers inside, such as a rocky core, an icy shell and a possible ocean. The problem is that many different layer structures fit the same data, and some of them differ a great deal.

Current methods often fit a single best model, or sample a few structures with simplified physics. That hides how wide the real uncertainty is. A good tool should give a full probability range for each layer's depth and density, and show how the choice of prior and noise model changes that range.

The ask is a Bayesian inversion code that takes gravity harmonics, rotation and tidal response data, and returns the spread of layer radii and densities. It must recover known interiors in synthetic tests, with uncertainty intervals that are honest.

## Why it matters

Planetary geophysicists and mission teams use the posterior to judge whether a moon likely has a subsurface ocean and how thick its ice is. On day one they would compare the spread of possible structures with the measured data, and choose which measurements to prioritise.

## The benchmark

Status: **needed**.

Synthetic interiors are generated with a known layer structure, using a public forward model for gravity and rotation. Noise is added at levels typical of published spacecraft tracking precision. The harness runs the inversion on a fixed set of such cases, kept in a hidden set by the benchmark keepers, and reports the error in each layer radius and the coverage of the 90 % intervals. Speed is measured on one 8-core laptop CPU.

## What exists today

Standard tools fit layered models to gravity and rotation data by least squares or grid search. Some groups use Markov chain Monte Carlo for a few layer types. These methods run quickly and are widely used, but they often report a single best model with limited uncertainty. Full Bayesian treatments with many layers and realistic priors exist in limited form and are slow to run.

## Where to start

Write the forward model first: gravity harmonics and rotational response for a few concentric layers, checked against an analytic uniform-sphere case. Then sample the layer parameters with an affine-invariant or nested sampler. Build synthetic interiors with known answers, and check coverage before testing on real data. Keep priors explicit and report how the result shifts when they change.

## What counts

The target is met when a solver passes both accuracy lines and the runtime line on the held-back set. Partial credit goes to a forward model that passes the analytic checks, and to a coverage test on a simple two-layer case.
