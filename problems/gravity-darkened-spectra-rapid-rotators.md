---
id: gravity-darkened-spectra-rapid-rotators
title: Spectra of rapidly rotating stars with gravity darkening
short: A way to compute the light from a fast-spinning star, which is brighter at the equator and cooler at the poles.
field: astrophysics
tags:
- rapid-rotation
- gravity-darkening
- spectrum-synthesis
- stellar-surfaces
- interferometry
difficulty: 42
benchmark: needed
status: open
reviewed: false
unlocks: Spectra of fast-spinning stars could be fitted with the shape and temperature variation built in, so that inferred masses and inclinations are not biased.
target:
- metric: Disc-integrated flux vs a reference integration over the stellar surface, 400–700 nm, rotation rates up to 90% of breakup
  goal: ≤ 0.5% error
- metric: Inferred inclination from synthetic spectra, bias vs input
  goal: ≤ 2°
- metric: Time for one disc-integrated spectrum, one CPU core
  goal: ≤ 5 s
compute: A spectrum takes a CPU core for seconds. Building the grid of atmospheres for the surface temperature range takes a few CPU-days on a cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A star that spins fast is flattened. Its equator is cooler in gravity and its poles are hotter, so the light we see depends on the angle we view it from. Spectra of such stars carry this information, but the usual models treat the star as a sphere. Predictions of the spectrum then give the wrong abundances, temperatures and inclinations. The task is to build a spectrum synthesis method that integrates the light over a rotating surface with a realistic temperature variation, uses atmosphere models at each local temperature and gravity, and returns the disc-integrated spectrum fast enough to fit data. The method must be checked against a full surface integration with a fine grid, so that its own shortcuts are measured.

## Why it matters

Spectroscopists studying hot and fast-spinning stars need to know their inclination and mass. Interferometry and spectroscopy of these stars disagree when the model ignores rotation. A correct model lets the two methods be combined.

## The benchmark

Status: **needed**.

The reference is a brute-force integration over a fine surface grid, using a standard von Zeipel-type gravity darkening law and the same atmosphere models. Test cases at rotation rates and inclinations not used in building the method are chosen after it is frozen. The harness reports the flux error against the brute-force integral, the inclination bias from synthetic spectra, and the time for one spectrum on one CPU core.

## What exists today

Rotation and gravity darkening are included in several stellar spectrum codes, usually with simplified surface integration or a fixed set of atmosphere models. Their results match brute-force integration well for slow rotators and less well near breakup. Few report inclination bias as a function of rotation rate.

## Where to start

Start with a slow rotator and a surface grid of a few hundred points. Compare the disc-integrated flux with a fine grid and measure the integration error. Then increase the rotation rate. Replace the fixed grid with an adaptive one near the equator, and check the spectra again.

## What counts

Meeting the target means matching the brute-force flux to 0.5% at rotation up to 90% of breakup, with inclination bias under 2 degrees and a 5-second spectrum on one CPU core. Partial credit goes to a method that meets the flux target for slow rotators only.
