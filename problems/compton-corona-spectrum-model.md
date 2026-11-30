---
id: compton-corona-spectrum-model
title: Fast X-ray spectrum model for hot coronas around black holes
short: A quick model of the X-ray light from the hot gas above an accretion disk, built to be fitted directly to X-ray telescope data.
field: astrophysics
tags:
- x-ray spectra
- corona
- compton scattering
- accretion
- radiative transfer
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Observers could fit the X-ray spectrum of a black hole binary in seconds, and infer the temperature and size of the hot corona from many observations at once.
target:
- metric: Agreement of the emergent spectrum with a full Monte Carlo radiative-transfer code, for a grid of coronal temperatures and optical depths, maximum relative error in photon counts across the energy band
  goal: ≤ 3 %
- metric: Time to compute one model spectrum, one laptop CPU
  goal: ≤ 0.1 s
- metric: Recovery of the coronal temperature from simulated observations with known input, mean absolute error
  goal: ≤ 10 %
compute: Building the model needs a few hundred full Monte Carlo runs on a CPU node. Each evaluation of the final model runs on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Around many black holes and neutron stars, a hot cloud of electrons sits above the accretion disk. Photons from the disk are scattered by these electrons and gain energy, which produces the X-ray light we observe. The shape of the spectrum depends on the temperature of the cloud, its thickness and its geometry.

The standard way to calculate this light is Monte Carlo radiative transfer, which follows many photons through the cloud. It is accurate but too slow to fit to data, because each fit needs many spectra. Simpler models are fast but often miss the curved shape near the high-energy cutoff.

The problem asks for a model that gives the coronal spectrum quickly and matches the Monte Carlo result to a stated accuracy. It must be smooth enough to use in a standard spectral fitting package.

## Why it matters

X-ray astronomers fit these models to data from black hole binaries and active galaxies. The fitted coronal temperature and size tell them about the physics of the corona. Faster models let them process large archives.

## The benchmark

Status: **needed**.

Reference spectra come from a public Monte Carlo radiative-transfer approach run on a grid of coronal temperatures and optical depths. A held-out set of parameter values, kept by the benchmark keepers, is used only for the final accuracy check. Recovery tests generate simulated observations with known coronal temperature and check how well the model recovers it. The harness reports the spectral error and the evaluation time on the stated CPU.

## What exists today

Monte Carlo codes give accurate spectra for many geometries but are too slow for direct fitting. Several analytic and table-based models are used in spectral fitting, and they are fast. Their accuracy is good for the typical range of temperatures and thin coronas, but they become less reliable at high optical depth and near the cutoff, and their uncertainties are rarely stated.

## Where to start

Run a Monte Carlo code on a grid of coronal temperatures and optical depths, keeping a small set of parameters held back. Fit a smooth representation of the spectrum on the grid, using a form that respects the known shape of the cutoff. Check the fit on the held-back parameters. Test the model by recovering known inputs from simulated observations. Package the model for a standard fitting tool, and publish the code and the table it was built from.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a model that meets the spectral line over a subset of the grid, and to a recovery test that shows where the temperature is not constrained.
