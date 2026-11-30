---
id: hyperon-nucleon-chiral-interaction-fit
title: Hyperon-nucleon chiral interaction fitted to scattering data
short: A nuclear force that includes lambda particles, a strange-quark cousin of the nucleon, with fitted constants and honest error bars.
field: nuclear
tags:
- hyperon-nucleon
- chiral-eft
- strangeness
- scattering
- hypernuclei
difficulty: 85
benchmark: needed
status: open
reviewed: false
unlocks: Hypernuclei, which contain strange particles, could be modeled from the forces rather than from fitted phenomenological models.
target:
- metric: Lambda-proton scattering cross section vs. measured data, lab energies up to a stated limit
  goal: Within 2σ of the data for ≥ 80% of points
- metric: Lambda binding energy in a light hypernucleus vs. measured value, same interaction
  goal: ≤ 0.5 MeV
- metric: Wall time for one hypernucleus calculation with the interaction, one 64-core CPU node
  goal: ≤ 72 hours
compute: Few-body and many-body calculations with strange baryons, which are costly. Needs a scattering data set and a few-body solver.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Lambda particles are heavier cousins of the nucleon that contain a strange quark. Their interactions with nucleons are needed to understand neutron stars and hypernuclei, which are nuclei with a lambda inside. Data for these interactions are sparse and less precise than for the nucleon, so the fits are poorly constrained. Chiral effective field theory can give a systematic form for these forces, but the number of constants to fit is large relative to the data. The problem asks for an open hyperon-nucleon interaction, fitted to the available scattering and hypernuclear data, with error bars that reflect the sparse data and the truncation of the expansion. It should predict the lambda binding in light hypernuclei.

## Why it matters

Nuclear and astrophysics groups who need the strange-baryon interaction would use it to model hypernuclei and dense matter. On day one, a user computes the lambda binding in a light hypernucleus and compares it with a measured value.

## The benchmark

Status: **needed**.

Reference data are the published lambda-proton scattering measurements and the measured binding energies of light hypernuclei. The benchmark fixes the data subset and the energy range before the freeze. A held-out set of hypernuclei and scattering points, chosen by the benchmark keepers after the freeze, is used for the final check. The harness reports the scattering agreement, the hypernuclear binding errors, and the run time on one 64-core CPU node.

## What exists today

Hyperon-nucleon interactions have been built from meson-exchange and chiral approaches, and they reproduce the small amount of scattering data with varying success. Light hypernuclei are described reasonably, but the spread between interactions is large. The data are too sparse to fix all the constants, so the error bars are dominated by the fit itself. No open, fitted, chiral hyperon-nucleon interaction with a full uncertainty analysis is widely available.

## Where to start

Start with the leading-order chiral hyperon-nucleon potential, and fit its constants to the lambda-proton scattering data in the lowest partial waves. Check the fit with a leave-out test on the data points. Then compute the lambda binding in the lightest hypernucleus with a few-body solver, and compare with the measured value. Add the next order and the truncation estimate. Report the spread from the fits, not only the best result.

## What counts

The target is met when the scattering agreement and the hypernuclear binding are within the stated goals on the held-out set, and the calculation fits the time limit. Partial credit goes to a fitted leading-order interaction with its scattering agreement documented, or to a correct binding energy for one hypernucleus.
