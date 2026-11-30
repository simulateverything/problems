---
id: double-diffusive-mixing-red-giants
title: Double-diffusive mixing model for red giant surfaces
short: A rule for how warm, heavy material sinks through a star's interior, which changes the chemistry of red giant surfaces.
field: astrophysics
tags:
- stellar-mixing
- red-giants
- thermohaline
- abundances
- one-dimensional-model
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Models of red giant surfaces and the chemistry of old stars could be trusted across a range of masses, instead of being tuned to one dataset.
target:
- metric: Surface carbon isotope ratio after the first dredge-up vs a measured red giant sample
  goal: within 20%
- metric: Surface lithium abundance after the first dredge-up vs measured giants of 1–1.5 M☉
  goal: within 0.2 dex
- metric: Wall time for a 1 M☉ track to the tip of the red giant branch, one CPU core
  goal: ≤ 10 min
compute: Each track is a few minutes on one CPU core. Calibrating the prescription needs a few hundred tracks, so a cluster for a few days.
starting_points:
- name: MESA documentation
  url: https://docs.mesastar.org
  note: A 1D code where this kind of mixing prescription is set up and tested.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a warm, heavy layer sits above a lighter one, the star can mix. This is called double-diffusive or thermohaline mixing. Heat and chemistry diffuse at different speeds, so a small mass of material can keep sinking long after ordinary convection stops. In red giants, this mixing carries carbon-depleted material to the surface and changes the ratio of carbon isotopes and the amount of lithium. Standard one-dimensional models often omit it, or add it with a coefficient that was chosen to fit one dataset. The task is to write a prescription with a physical basis, check it against three-dimensional simulations of the instability, and show that it reproduces the surface chemistry of giants across a range of masses.

## Why it matters

Chemical tagging of stars and galactic archaeology depend on knowing what the surface of a red giant looks like. Researchers use these surfaces to read the chemistry of a stellar population. A prescription that works across masses lets them correct that reading.

## The benchmark

Status: **needed**.

Reference data are measured surface carbon isotope ratios and lithium abundances of field red giants with known masses, and three-dimensional simulations of thermohaline mixing at the same stellar conditions. Calibration uses one subset of giants. The test subset is chosen after the prescription is frozen. The harness reports the surface ratios, the lithium abundance, and the timing of a standard 1 M☉ track.

## What exists today

One-dimensional codes can include thermohaline mixing with a coefficient set by eye or by fitting one dataset. Three-dimensional simulations of the instability exist for limited conditions. The best-known prescriptions reproduce the carbon isotope ratio in some giants and miss the lithium abundance in others. A single prescription that matches both across a range of masses has not been shown.

## Where to start

Begin with a single 1 M☉ giant and vary the thermohaline coefficient to match its surface carbon isotope ratio. Then test the same coefficient on a 1.5 M☉ giant and check whether the lithium abundance follows. Write the prescription in terms of local gradients and diffusivities, not free numbers tied to one star, and document its range of validity.

## What counts

Meeting the target means matching the carbon isotope ratio to within 20% and the lithium abundance to within 0.2 dex across the test giants. Partial credit goes to a prescription that fits carbon alone, or one that works for single-mass giants only.
