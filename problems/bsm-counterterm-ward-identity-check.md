---
id: bsm-counterterm-ward-identity-check
title: Automated counterterms and Ward identity checks for new-model loop calculations
short: A generator that builds renormalization counterterms for a new model and checks the gauge identities that the results must satisfy.
field: particle
tags:
- renormalization
- counterterms
- ward-identities
- beyond-standard-model
- loop-calculations
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: A new model's one-loop calculations could be trusted sooner, because the renormalization and the gauge checks come from a tested generator.
target:
- metric: Renormalized one-loop self-energies and vertices against a published reference set for the Standard Model, relative difference
  goal: ≤ 10⁻⁸
- metric: Ward identity violation for a held-out BSM model, relative to the size of the individual contributions
  goal: ≤ 10⁻⁸
- metric: Time to generate counterterms for a model with 30 fields and 100 couplings, one laptop CPU
  goal: ≤ 10 min
compute: Generation is symbolic and modest in cost. Checks need numerical evaluation at a few kinematic points.
starting_points:
- name: FeynRules
  url: https://feynrules.irmp.ucl.ac.be
  note: Tool that defines models and their Feynman rules, the input this generator needs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A loop calculation in a quantum field theory gives infinite results that must be removed by renormalization. The removal is done by counterterms, which are added to the Lagrangian and fixed by conditions on masses, couplings and fields. For a new model, the counterterms and the scheme conditions have to be built for every parameter, and mistakes are easy to make.

Gauge symmetry and related Ward identities give a strong check: the renormalized results must satisfy them, and a violation points to a wrong counterterm or a wrong scheme. Such checks are routine in the Standard Model, but for many beyond-Standard-Model models they are done only partly.

The ask is a generator that builds the counterterms for a new model from its Lagrangian, applies a stated renormalization scheme, and passes the Ward identity checks on a held-out model to the stated precision.

## Why it matters

Theorists who build new models need renormalized one-loop results to make predictions for colliders and for precision observables. Automated counterterms and checks make these predictions faster to produce and less prone to hidden errors.

## The benchmark

Status: **needed**.

The reference is a published Standard Model renormalization set, with one-loop self-energies and vertices at fixed kinematics. The held-out part is a beyond-Standard-Model model with a different field content, chosen after the generator is frozen, with its Ward identities checked numerically. The harness compares the Standard Model results with the reference and measures the Ward identity violations on the held-out model.

## What exists today

Standard tools generate counterterms for many models, and several of them check Ward identities as part of their output. Coverage is good for common extensions, but results for unusual models are often checked by hand, and public checks across a wide range of models are limited.

## Where to start

Generate the one-loop counterterms for the Standard Model in one renormalization scheme, and compare with a published set at fixed kinematics. Then add a simple extension, such as an extra scalar, and check the Ward identity numerically. Extend to a model with a new gauge group and a fermion sector, and record each failure.

## What counts

The generator meets the target when the Standard Model results match the reference and the held-out model passes the Ward identity test at the stated precision and time. Partial credit goes to correct counterterms for the Standard Model, and to a Ward identity check that catches a deliberately wrong counterterm.
