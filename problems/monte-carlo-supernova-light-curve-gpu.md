---
id: monte-carlo-supernova-light-curve-gpu
title: GPU Monte Carlo radiative transfer for supernova light curves
short: A fast simulation of how light from an expanding supernova travels through its debris, using many random photon paths on graphics processors.
field: astrophysics
tags:
- monte-carlo
- radiative-transfer
- supernovae
- gpu
- spectra
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Light curves and spectra of supernovae could be computed for many ejecta models in one day, which makes the model comparisons with surveys practical.
target:
- metric: Light curve and spectra vs a reference radiative transfer code on the same ejecta models, RMS magnitude difference
  goal: ≤ 0.05 mag
- metric: Spectral flux vs the same reference, RMS error across 300–900 nm at twenty days
  goal: ≤ 5%
- metric: Wall time for one light curve with 10⁷ photon packets, one H100 GPU
  goal: ≤ 10 min
compute: One model takes a GPU for minutes. Surveys of a few hundred models take a GPU node for a few days.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Light from a supernova is made in a hot, expanding cloud of debris, and it travels through the cloud by being absorbed and re-emitted at many wavelengths. Monte Carlo methods follow the light as millions of photon packets, each a random path between interactions. They handle complicated geometry and line effects well, but they are slow, and each light curve needs many packets for a clean signal. Running them on graphics processors could make surveys of models practical, but the noise and the handling of atomic data must be controlled. The task is to build a GPU Monte Carlo transfer code that reproduces a reference code's light curves and spectra on the same models, with its statistical noise shown to be below the stated tolerance.

## Why it matters

Supernova modellers compare their explosion models with observed light curves and spectra, and every comparison needs many model calculations. A fast transfer code lets them scan the parameter space instead of testing a few choices.

## The benchmark

Status: **needed**.

The reference is an established radiative transfer code run on the same ejecta models, with the same atomic data and opacities. Ejecta models not used in tuning are generated after the code is frozen. The harness reports the magnitude and spectral errors against the reference, the statistical noise of the packets, and the time for one light curve on one H100.

## What exists today

Monte Carlo radiative transfer codes for supernovae are widely used and accurate, and they run on CPU clusters for hours per model. GPU versions exist for simpler problems. Their agreement with reference codes has been shown for a few models, and the noise level for a given packet count is not always reported.

## Where to start

Begin with a homologous expanding sphere of one composition and a grey opacity. Check the light curve against an analytic solution. Add the wavelength-dependent opacity and then the line transport. Compare each step with the reference code on the same model before continuing.

## What counts

Meeting the target means matching the reference light curves within 0.05 magnitudes and spectra within 5%, with one light curve in ten minutes on one H100. Partial credit goes to a code that meets the light curve target with grey opacity only.
