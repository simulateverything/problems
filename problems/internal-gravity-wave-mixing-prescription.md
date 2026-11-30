---
id: internal-gravity-wave-mixing-prescription
title: Gravity wave mixing prescription for stellar radiative zones
short: A rule for how waves inside stars carry spin and chemistry across layers that are otherwise still.
field: astrophysics
tags:
- gravity-waves
- stellar-mixing
- angular-momentum
- radiative-zones
- transport
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Stellar models could include wave-driven mixing and spin transfer in the stable layers of stars, the part that has been left out or tuned by hand.
target:
- metric: Angular momentum transport rate vs a 3D simulation of wave excitation at a convective boundary
  goal: within a factor of 2
- metric: Mixing diffusivity profile vs the same 3D reference, RMS error in log space
  goal: ≤ 0.3 dex
- metric: Wall time for a 5 M☉ track through core helium burning, one CPU core
  goal: ≤ 1 h
compute: Reference 3D runs take a GPU for a few days each. Calibrating the prescription needs about twenty such runs, so a GPU node for a few weeks.
starting_points:
- name: MESA documentation
  url: https://docs.mesastar.org
  note: A 1D stellar code where wave-driven transport terms are implemented and can be tested.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Convection stirs the inside of a star, and its edges send waves into the calm layers above and below. These internal gravity waves travel outward, deposit their momentum, and carry spin and chemical material with them. The effect is strongest in massive stars and in the cores of giants. Standard one-dimensional models leave it out or add it with a free coefficient. Realistic values need the wave flux leaving a convective boundary and how it dissipates. The task is to write a prescription for wave-driven transport that follows from the wave flux, matches what three-dimensional simulations show at the boundary, and does not break the surface abundances or spin rates that other constraints already fix.

## Why it matters

Models of stellar rotation, chemical mixing and the spin of compact remnants all depend on how waves move angular momentum through a star. A prescription with a physical basis lets population studies predict these properties with fewer free choices.

## The benchmark

Status: **needed**.

Reference data are 3D simulations of wave excitation at convective boundaries of massive and intermediate-mass stars, run at higher resolution than the 1D model. The calibration uses a subset of the simulated boundaries, and the test uses others, chosen after the prescription is frozen. The harness reports the transport rate ratio and diffusivity profile error against the 3D reference, and the wall time of a 5 M☉ track on one CPU core.

## What exists today

Analytic wave-transport prescriptions have been added to some 1D codes and calibrated on a few cases. Three-dimensional simulations of wave excitation exist for limited masses and show that the flux is large but depends strongly on boundary properties. Few 1D prescriptions have been tested against these results across a range of masses, so the match is known only in parts.

## Where to start

Begin with a single 5 M☉ star and the wave flux from its core convection, using a published 3D estimate of the flux. Write the transport as a diffusion whose coefficient follows from the wave energy flux and its damping. Compare the resulting angular momentum transport with one 3D boundary before adding any other mass. Keep the free parameters few and report their ranges.

## What counts

Meeting the target means matching the 3D transport rate to within a factor of 2 and the diffusivity profile to within 0.3 dex, with a 5 M☉ track in under an hour on one CPU core. Partial credit goes to a prescription that matches the transport rate alone, or one that works for massive stars but not for intermediate-mass giants.
