---
id: global-optical-potential-bayesian-uncertainty
title: Global optical potential with Bayesian uncertainty
short: A fit of the potential that describes how nucleons scatter off nuclei, with a range of plausible values for each parameter.
field: nuclear
tags:
- optical-potential
- nucleon-nucleus
- bayesian
- uncertainty
- reaction-theory
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Reaction calculations for nuclei far from stability could use optical potentials with honest error bars, which matters for reaction rates and for the design of experiments.
target:
- metric: Posterior predictive coverage of held-out elastic angular distributions for nucleon scattering, mass numbers 40 to 240
  goal: ≥ 90% inside the 95% band
- metric: Wall time for one full global fit with emulated calculations, one 64-core CPU node
  goal: ≤ 72 hours
- metric: Agreement with a reference fit on a reduced data set, central parameter values
  goal: ≤ 0.5 posterior width
compute: Many thousands of scattering calculations, made fast by an emulator trained on full runs. Needs a CPU node, public scattering data, and a reference sampler.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An optical potential replaces the many-body details of a nucleus with a simple potential, and it describes how nucleons and other projectiles scatter off the nucleus. Its parameters are fitted to elastic scattering data. The usual fits give one best set of parameters, and their predictions far from the data are not well understood. Reaction calculations for unstable nuclei need these potentials in a region where no data exist. The problem asks for a global fit that gives a posterior for the parameters, uses emulators to make the fit affordable, and checks that the bands cover held-out data at the stated rate.

## Why it matters

Groups that calculate reactions with rare isotopes would use the bands to judge whether a predicted cross section is reliable. On day one, a user chooses a target and projectile, gets the optical potential with its band, and computes the predicted angular distribution.

## The benchmark

Status: **needed**.

Reference data are public nucleon-nucleus elastic scattering measurements, with their published uncertainties. A reference run uses a slow sampler on a reduced data set to check the emulator-based posterior. The benchmark fixes the data subset and the priors before the freeze. A held-out set of targets and energies, chosen by the benchmark keepers after the freeze, is used for the coverage test. The harness reports coverage, run time on one 64-core CPU node, and agreement with the reference fit.

## What exists today

Global optical potentials have been fitted for nucleons and some light projectiles across wide ranges of mass and energy. Their predictions are widely used, and their errors are known to grow away from the fitted data. Bayesian treatments exist for some potential families. Most published potentials give best-fit parameters without a posterior, and open tools for the full posterior are rare.

## Where to start

Start with one potential family and a small set of nuclei with dense data. Fit the parameters to elastic angular distributions, using a standard reaction code. Train an emulator on a few dozen full runs, and check its accuracy. Sample the posterior with an affine-invariant or nested sampler, and compare with a reference chain on the reduced set. Check the coverage on held-out targets, and widen the bands only where the test says it is needed.

## What counts

The target is met when coverage of held-out points is at least 90% within the 95% band, the global fit fits the time limit, and the central values agree with the reference fit within half a posterior width. Partial credit goes to a correct posterior for one target mass range, or to an emulator that passes its accuracy check.
