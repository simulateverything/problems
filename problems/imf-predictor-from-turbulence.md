---
id: imf-predictor-from-turbulence
title: Predictor of the stellar initial mass function from cloud turbulence
short: A model that predicts how many stars of each mass form in a cloud, from the turbulence in the cloud, and checks the prediction against counted stars in real clusters.
field: astrophysics
tags:
- initial mass function
- turbulence
- star formation
- statistics
- clusters
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: Galaxy and cluster models could predict the number of massive stars from the conditions of each star-forming region, and the origin of the stellar mass distribution could be tested rather than assumed.
target:
- metric: Mean absolute error in the logarithmic slope of the mass function above 1 solar mass, versus counted populations in a held-out set of clusters
  goal: ≤ 0.1
- metric: Agreement of the predicted characteristic mass with the observed value in held-out regions, mean absolute error in log10 solar masses
  goal: ≤ 0.15 dex
- metric: Time to produce a mass function from one cloud model, one 64-core CPU node
  goal: ≤ 10 min
compute: Calibration needs a set of cloud simulations that form stars, which is a large GPU or CPU job. The predictor itself runs quickly on a node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most stars are low-mass, and only a few are massive. The distribution of stellar masses that forms in a region is called the initial mass function. Its shape is one of the most important facts for the light and the chemistry of galaxies, yet its origin is still debated.

Turbulence in the cloud is one candidate, because it sets which fragments collapse and how much mass each one gains. Simulations can reproduce a mass function, but many of them rely on settings that were chosen to match the answer, and they do not explain why the same shape appears in different places.

The problem asks for a predictor that takes the turbulence and density of a cloud and returns its mass function, with no tuning to the answer. It must match counted populations in clusters it was not built for.

## Why it matters

Galaxy modellers need the mass function to predict the light and the metal production of star-forming regions. Cluster astronomers use a predictor to check whether an observed population is typical or unusual.

## The benchmark

Status: **needed**.

Reference mass functions come from counted stellar populations in published catalogues of nearby clusters. A set of clusters is held back by the benchmark keepers, chosen after the predictor is frozen, and is not used in calibration. The harness reports the slope and characteristic mass errors on that set and times one prediction on the stated CPU node.

## What exists today

Several theories link the mass function to turbulence and to gravitational collapse, and simulations reproduce a similar shape. The predicted slope at high mass is in reasonable agreement with observations in many regions, but the characteristic mass depends on settings and on the treatment of feedback. Few theories are tested on blind clusters with stated errors.

## Where to start

Choose a theory that links turbulence and density to a fragment mass distribution, with a small set of physical inputs. Set the inputs from simulated clouds without using the mass function as a target. Predict the mass function for a set of clusters and compare with the counts, using a held-back set. Report which inputs matter most and where the prediction fails. Publish the predictor and the comparison.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a predictor that meets the slope line for one range of cloud density, and to a documented comparison of predicted and counted characteristic masses.
