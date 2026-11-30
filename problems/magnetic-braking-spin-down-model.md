---
id: magnetic-braking-spin-down-model
title: Spin-down model for Sun-like stars, calibrated on open clusters
short: A quick model of how Sun-like stars slow their spin as they age, checked against star clusters of known age.
field: astrophysics
tags:
- magnetic-braking
- stellar-rotation
- gyrochronology
- star-clusters
- spin-down
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Ages of field stars could be estimated from their rotation periods with known error, which feeds exoplanet and galactic archaeology studies.
target:
- metric: Rotation period vs age in open clusters aged 0.1–4 Gyr, held-out clusters, Sun-like stars
  goal: within 10%
- metric: Age recovered from rotation period for held-out field stars with known ages, bias
  goal: ≤ 0.1 dex
- metric: Time to evolve 10⁶ stars with the model, one 64-core CPU node
  goal: ≤ 1 min
compute: A few CPU-hours on a laptop to fit and test the model. A full population run takes one node for under a minute.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Sun-like stars spin fast when young and slow down as they age. The main cause is a magnetised wind that carries away angular momentum, and the rate depends on the star's rotation, mass and age. Observed rotation periods in open clusters of known age show a clear trend, so a rotation period can give an age. The trend is well measured for Sun-like stars but has scatter, and the models that explain it are simple and fitted to a few clusters. The task is to build a spin-down model with a physical basis that matches rotation periods in clusters of known age, predicts ages for field stars, and is fast enough to run for millions of stars.

## Why it matters

Exoplanet host ages and the age spreads of Milky Way populations are often estimated from rotation. A model that is checked on held-out clusters tells those teams how far they can trust a rotation age.

## The benchmark

Status: **needed**.

Reference data are rotation periods of Sun-like stars in open clusters with independently known ages, and field stars with ages from asteroseismology or binary systems. The model is fitted on some clusters, and the test clusters and field stars are chosen after the model is frozen. The harness reports the period error for held-out clusters, the age bias for field stars, and the population run time on a 64-core node.

## What exists today

Empirical gyrochronology relations fitted to open clusters give ages to about 10–15% for Sun-like stars in the middle of their range. They are less reliable for very young or very old stars, and for stars that spin unusually fast or slow. Physical spin-down models exist but are fitted to a small number of clusters.

## Where to start

Begin with the empirical relation for a single mass. Fit the spin-down rate against the held-out clusters and measure where it fails. Replace the empirical law with a torque that depends on rotation and mass, and fit its coefficients. Test on the field stars with ages from independent methods before extending to other masses.

## What counts

Meeting the target means predicting held-out cluster periods to within 10%, and field star ages to 0.1 dex, with 10⁶ stars in one minute on a 64-core node. Partial credit goes to a model that meets the target for stars between 0.8 and 1.2 solar masses only.
