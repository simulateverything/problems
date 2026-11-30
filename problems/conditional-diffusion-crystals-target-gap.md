---
id: conditional-diffusion-crystals-target-gap
title: Generative model for crystals with a target band gap
short: A trained model that proposes new crystal structures whose electronic band gap is set to a value the user asks for.
field: materials
tags:
- generative-models
- diffusion
- band-gap
- inverse-design
- crystals
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Solar and electronics researchers could ask for a crystal with a given band gap and get candidate structures to check, instead of screening lists by hand.
target:
- metric: Band gap of generated structures against the target, checked by a reference band calculation on a held-out set of targets
  goal: Within 0.3 eV for ≥ 50 % of samples
- metric: Fraction of generated structures that are stable against a trusted reference energy method
  goal: ≥ 30 %
- metric: Fraction of stable, distinct structures that are not in the training set
  goal: ≥ 80 %
compute: Training needs a large database of structures with gaps, and reference calculations for checking. Sampling is cheap on one GPU.
starting_points:
- name: MatterGen
  url: https://github.com/microsoft/mattergen
  note: An open generative model for inorganic crystals that can be conditioned on properties, a starting point for the conditioning.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A generative model for crystals learns what real structures look like, and can produce new ones. Asking for a particular property is the next step: a solar absorber needs a band gap of about a given size, and a model that gives structures with that gap would save a lot of screening.

Conditioning on a property is hard for three reasons. The property data are sparse and noisy. A structure can have the right gap and still be unstable. And a model can learn to copy training structures that have the gap, which is not a discovery.

The ask is a conditional generative model that takes a target band gap and returns new crystal structures. Its samples must be checked with a band calculation and a stability test on held-out targets, and a useful share of them must be new and stable.

## Why it matters

Solar cell, LED and transistor researchers would use it on day one. They would enter the gap they need, sample candidate structures, and send the stable, new ones to a band calculation and then to synthesis planning.

## The benchmark

Status: **needed**.

Reference data are band gaps and stability energies from a published crystal database, computed with an established reference method, and the structures in the training set. The benchmark keepers hold back a held-out set of target gaps and their reference structures, which are not released. The harness reports the gap accuracy, the stability fraction and the novelty fraction on the held-out targets, and times sampling on one H100 GPU.

## What exists today

MatterGen and CDVAE are open generative models for crystals, and MatterGen can be conditioned on some properties. Their reported gap accuracy and novelty depend on the test set and the reference method. Conditioning on a band gap with a held-out check of gap, stability and novelty together is not yet a standard open result.

## Where to start

Start with an open generative model and a published property dataset. Add a gap condition with a classifier-free guidance step, and check the gap of samples on a few targets using a reference band calculation. Measure stability with a fixed reference method, and novelty against the training set. Hold back the target gaps during testing, and report results at each target separately.

## What counts

Meeting the target needs the gap accuracy, the stability fraction and the novelty fraction together. Partial results are a conditioned model that hits the gap target on one set of held-out gaps, and a stable and new fraction reported for the same samples.
