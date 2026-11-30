---
id: generative-design-of-van-der-waals-layers
title: Generative design of two-dimensional van der Waals layered crystals
short: A model that proposes new layered crystals, which are stacks of thin sheets held together by weak forces, with a chosen layer thickness and band gap.
field: materials
tags:
- two-dimensional-materials
- van-der-waals
- generative-models
- layered-crystals
- band-gap
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Researchers making thin electronic layers could find new sheet materials for transistors or sensors, without trying each known layered family in turn.
target:
- metric: Interlayer binding energy and layer stability of held-out proposals against a reference method with a van der Waals correction
  goal: Agreement with the reference in ≥ 85 % of cases
- metric: Band gap of held-out layered compounds against measured gaps from published studies
  goal: Error ≤ 0.3 eV
- metric: Time to generate and score 1000 proposals, one H100 GPU
  goal: ≤ 2 hours
compute: A GPU for generation and a CPU or GPU cluster for the reference checks on the top proposals.
starting_points:
- name: MatterGen
  url: https://github.com/microsoft/mattergen
  note: An open generative model for crystals, which can be adapted to layered structures with a suitable training set.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Layered crystals are made of sheets a few atoms thick, which are held to each other by weak van der Waals forces. Their thin sheets can be made into transistors, light detectors and membranes. The known layered family is large but not complete, and each new one is found by chance or by hand-picking.

A generative model could propose new layered structures, if it is taught to put the weak sheet bonding in the right place. Layered structures are a small part of the crystal data, and the weak bonding is hard for many reference methods unless they include a correction for it.

The ask is a generative model for layered crystals, which proposes new structures with a chosen band gap and a stable layer, checked against a reference method with a correction for the weak bonding, on held-out layered compounds.

## Why it matters

Researchers who make thin electronic and sensing layers would use it on day one. They would generate candidate layered crystals, check the top ones for stability, and choose a few to grow or exfoliate.

## The benchmark

Status: **needed**.

Reference data are binding energies and band gaps from a reference method with a van der Waals correction, and measured band gaps of layered compounds from published studies. The benchmark keepers hold back a held-out set of layered compounds that is not released. The harness reports the binding and stability agreement and the gap error on this set, and times generation and scoring on one H100 GPU.

## What exists today

Two-dimensional materials databases list many candidate layered compounds, and generative models have been trained on general crystal data. Few studies have trained a generator on layered structures alone, and the weak bonding is often not checked carefully. No open generator for layered crystals is known to me that is tested on held-out layered compounds with a van der Waals reference.

## Where to start

Collect a set of known layered crystals with binding energies and measured gaps. Use an open generative model, fine-tuned on the layered set, to propose new structures. Check the top proposals with a reference method that includes a van der Waals correction. Hold back a family of layered compounds for testing, and report the binding error and the gap error separately.

## What counts

Meeting the target needs the binding agreement, the gap error and the timing together. Partial results are a generator that proposes layered structures that pass the binding check on a held-out family, and a gap estimate within the limit for known layered compounds.
