---
id: cmb-spectral-distortion-full-thermalization
title: CMB spectral distortions with full thermalization physics
short: A fast calculation of the small departures of the CMB from a perfect blackbody spectrum, including the early-universe physics that sets them.
field: cosmology
tags:
- spectral-distortions
- cmb
- thermalization
- boltzmann
- cosmology
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: Future spectrometer experiments could test for energy release in the early universe, with theory accurate enough to separate real signals from model error.
target:
- metric: Mu and y distortion amplitudes, and the full spectral shape, against a full numerical solution of the photon Boltzmann equation, for ΛCDM with energy injection at redshifts 10³ to 10⁶
  goal: ≤ 1%
- metric: Wall time for the full distorted spectrum of one model, one laptop CPU core
  goal: ≤ 10 s
- metric: Spectral residual between 30 GHz and 1 THz compared with the full numerical solution, max relative difference
  goal: ≤ 2%
compute: CPU work, plus a full-physics reference code. Several months of work, with specialist physics knowledge needed.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The CMB looks like a near-perfect blackbody at a temperature of about 2.7 K. Energy released or absorbed in the early universe, for example by decaying particles, shock heating or evaporating primordial black holes, can push the spectrum slightly away from this shape. These spectral distortions are tiny, but future experiments aim to measure them.

Predicting a distortion needs the photons' energy distribution, coupled to scattering with electrons and to the expansion, followed through a wide range of redshifts. Fast approximations exist for the main shapes, called the mu and y distortions. They do not fully cover the transition between the two regimes, or injection at early times.

The problem asks for a calculation of the full distorted spectrum that is fast enough for a sampler and accurate against a full numerical solution. It must handle energy injection at any redshift, and it should say where its approximation breaks down.

## Why it matters

Theorists testing particle physics models that release energy in the early universe would use it on day one. Teams planning spectral surveys would use it to set the requirements for their instruments.

## The benchmark

Status: **needed**.

The reference is a full numerical solution of the photon Boltzmann equation, including Compton scattering, double Compton scattering and bremsstrahlung, for injection scenarios at redshifts from 10³ to 10⁶. Scenarios are drawn before freezing. A held-out set of injection histories is chosen by the benchmark keepers after freezing, including histories not in the training set. The harness compares spectra between 30 GHz and 1 THz, and times each run on one laptop CPU core.

## What exists today

Approximate treatments give the mu and y amplitudes in closed form and are fast. Numerical codes that solve the full problem exist and are used for careful work, but they are slow for scans. Their agreement at the level needed for future experiments depends on the injection scenario, and checks across scenarios are not routinely published. A fast calculation that covers the full spectrum and is tested on fresh scenarios is not yet standard.

## Where to start

Start with a fixed standard model and one injection redshift, and reproduce the reference spectrum with a Green's function approach. Check where the mu and y approximation fails, and add a correction table for the transition. Extend to a sum over injection redshifts with stable interpolation. Test on histories that are not smooth, such as short bursts.

## What counts

Meets the target if all three lines pass on the held-out scenarios. Partial credit for a correct spectrum with injection at redshifts below 10⁵, or for a fast mu-y model with correction, accurate only within the stated range.
