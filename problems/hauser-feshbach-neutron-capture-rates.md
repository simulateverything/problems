---
id: hauser-feshbach-neutron-capture-rates
title: Hauser-Feshbach neutron capture rates for unstable nuclei
short: A fast, checked method that estimates how often unstable nuclei capture neutrons in the hot, neutron-rich environments where heavy elements form.
field: astrophysics
tags:
- neutron capture
- hauser-feshbach
- nuclear reactions
- r-process
- nuclear data
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Networks could use computed capture rates for the many unstable nuclei that will never be measured, and experiments could be aimed at the rates that matter most.
target:
- metric: Ratio of predicted to measured neutron capture cross sections on a blind set of stable and near-stable nuclei
  goal: within a factor of 2 for 90 % of the set
- metric: Rate calculation time for 10⁴ nuclei across a temperature grid, one H100 GPU
  goal: ≤ 1 hour
- metric: Mean log10 error of the stellar rate compared with a reference statistical code, for a grid of nuclei
  goal: ≤ 0.3 dex
compute: Full calculations for a chart of nuclei need many thousands of nuclear model evaluations, each with a Monte Carlo or statistical sampling step. The reference runs need a CPU cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Heavy elements form when a nucleus captures a neutron faster than it can decay. Many of the nuclei involved are unstable and have never been studied in a lab. For those nuclei, the capture rate must be calculated from nuclear models.

The standard method, called Hauser-Feshbach, averages over many possible states of the compound nucleus. Its results depend on level densities, transmission coefficients and the properties of excited states, all of which are uncertain far from stability. Evaluating it for thousands of nuclei at many temperatures is slow when done carefully.

The problem asks for a fast implementation of this method for neutron capture on unstable nuclei, with a clear view of its uncertainty. It must match measured cross sections where they exist, and it must reproduce a trusted reference code where measurements are missing.

## Why it matters

Nuclear astrophysicists use these rates in r-process networks. Experimental groups use the same calculations to choose which nuclei to measure. A faster method lets them test many model choices instead of picking one.

## The benchmark

Status: **needed**.

Reference cross sections are measured values for stable and near-stable nuclei, taken from published nuclear data libraries. The benchmark keepers hold back a blind set chosen after the code is frozen. Stellar rates are checked against a trusted reference statistical code on a grid of nuclei that the method was not tuned on. The harness reports the factor-of-two coverage and the log error. Timing runs on the stated GPU.

## What exists today

Mature Hauser-Feshbach codes give good agreement with measurements for many stable nuclei, and are used in libraries for astrophysics and reactor design. Their predictions far from stability are much less certain, because level densities and gamma strength are poorly known there. Running them for large grids is slow, and the choice of model inputs can change the rate by large factors.

## Where to start

Begin with a standard Hauser-Feshbach formulation and check it against measured cross sections for stable nuclei. Parameterise level densities and gamma strength with a small set of options, and use the options to estimate the uncertainty. Port the core calculation to the GPU, batching over nuclei and temperatures. Compare with a reference statistical code on a grid of nuclei and find where they disagree. Publish a table of rates with an uncertainty band for each entry.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a faster method that meets the accuracy line for stable nuclei, and to a documented set of disagreements with a reference code that identifies the inputs responsible.
