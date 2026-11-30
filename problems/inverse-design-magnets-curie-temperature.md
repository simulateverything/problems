---
id: inverse-design-magnets-curie-temperature
title: Inverse design of magnets with a target Curie temperature
short: A model that proposes new magnetic compounds that should stay magnetic up to a chosen temperature, which is set by how strongly their atoms pull on each other.
field: materials
tags:
- magnetism
- curie-temperature
- inverse-design
- generative-models
- spin
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: Magnet developers could look for compounds that stay magnetic at a set temperature, which is the first gate for permanent magnets and spin devices.
target:
- metric: Curie temperature of held-out magnetic compounds against measured values from published studies
  goal: Error ≤ 50 K
- metric: Stability of proposed magnets against a trusted reference energy method, on a held-out set
  goal: ≥ 30 % stable
- metric: Wall time for the Curie temperature of one proposed compound, one H100 GPU
  goal: ≤ 12 hours
compute: A GPU cluster for the reference magnetic calculations on each proposal. Estimating the Curie temperature needs many spin configurations for each compound.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A magnet keeps its order up to a Curie temperature, above which thermal motion destroys it. Permanent magnets for motors and generators need a high temperature, and spin devices need one near room temperature. Most useful magnets are rare-earth compounds, and the search for a better one is slow because each Curie temperature is hard to compute.

Generative models could propose new magnetic compounds, and an estimate of the Curie temperature could rank them. Such estimates use exchange couplings from electronic calculations, followed by a statistical model of the spin order, and they are only as good as the couplings. Errors in the couplings can change the ranking.

The ask is a generative model that proposes magnetic compounds with a chosen Curie temperature, checked on held-out compounds against measured values, with a stability test and a clear account of the coupling errors.

## Why it matters

Designers of permanent magnets and spintronic devices would use it on day one. They would set a target temperature, generate candidates, and pick the few that are stable enough to test in the lab.

## The benchmark

Status: **needed**.

Reference data are measured Curie temperatures from published studies of magnetic compounds, and stability energies from a trusted electronic structure reference method. The benchmark keepers hold back a held-out set of compounds that is not released, so that models cannot be trained on it. The harness reports the Curie temperature error and the stable fraction on this set, and times one estimate on one H100 GPU.

## What exists today

Exchange couplings and Monte Carlo estimates of the Curie temperature exist for many magnets, and they have been used for screening. Their accuracy depends on the coupling model, and errors of tens of kelvin are typical for good cases. Generative models that target a Curie temperature are at an early stage, and few are checked on held-out compounds.

## Where to start

Compute Curie temperatures for a small set of known magnets with a standard coupling and Monte Carlo workflow, and compare with measured values. Choose a generative model and condition it on a coupling strength, not on the Curie temperature directly, to keep the cost down. Test the top proposals on a held-out set of compounds, and report the error for each family.

## What counts

Meeting the target needs the Curie temperature error, the stable fraction and the run time together. Partial results are a Curie temperature estimate that matches measured values on one family of magnets, and a generator that keeps most proposals stable on a small held-out set.
