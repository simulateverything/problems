---
id: generative-design-of-solid-electrolytes
title: Generative design of solid electrolytes with wide stability windows
short: A model that proposes new crystalline solid electrolytes for batteries, aiming at compounds that conduct ions and stay stable against the electrodes.
field: materials
tags:
- solid-electrolytes
- batteries
- generative-models
- electrochemical-stability
- inverse-design
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Battery researchers could choose candidate solid electrolytes from a list that already meets the stability target, and focus lab work on the ones most likely to conduct well.
target:
- metric: Electrochemical stability window of held-out proposed compounds, against a reference calculation of the same window
  goal: Error ≤ 0.3 V
- metric: Fraction of proposed compounds that are stable against a trusted reference energy method
  goal: ≥ 40 %
- metric: Ionic conductivity of the top ten proposals, against measured conductivity of known solid electrolytes from published studies
  goal: Correct ranking of ≥ 70 % of pairs
compute: A GPU for generation and a CPU cluster for reference stability windows. Ionic conductivity estimates need long molecular runs on a GPU for each top candidate.
starting_points:
- name: MatterGen
  url: https://github.com/microsoft/mattergen
  note: An open generative model for crystals that can be conditioned on properties, a starting point for conditioning on stability.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A solid electrolyte is a crystal that carries lithium or sodium ions and blocks electrons. It can make batteries safer and allow metal electrodes. To work, it must conduct ions well, and it must stay stable when it touches the electrodes, which happens over a window of voltages. Few known solids meet both needs, and the search space is large.

A generative model could propose new candidates, but its samples must pass two checks. The stability window is computed with a reference method, and the conductivity must be estimated from structure, which is a slow step. A good model should give a high share of stable proposals, and its ranking should match the known conductivities.

The ask is a generative model that proposes solid electrolytes with a wide stability window and a high predicted ionic conductivity, and that is checked on held-out compounds against reference windows and measured conductivities.

## Why it matters

Battery researchers and cell designers would use it on day one. They would generate proposals, filter them by stability, and send the top ones to conductivity measurements or to a detailed simulation of ion transport.

## The benchmark

Status: **needed**.

Reference data are electrochemical stability windows from reference calculations on proposed and known compounds, and measured ionic conductivities of known solid electrolytes from published studies. The benchmark keepers hold back a held-out set of compounds with their windows, which is not released. The harness reports the window error, the stable fraction and the ranking accuracy on the held-out set.

## What exists today

Open generative models for crystals exist, and stability windows can be estimated from reference calculations for a fixed set of compounds. Conductivity is usually estimated from short molecular runs or from known trends, and few studies check a generative model's top proposals against measured conductivities. No open workflow is known to me that covers generation, window and conductivity estimates together on a held-out set.

## Where to start

Start with a known set of solid electrolytes with measured conductivities and reference windows. Condition an open generative model on stability, and test its samples on a held-out set of known compounds. Use a fast conductivity estimate for the top ten, and check the ranking against the measured values. Report the errors and the stable fraction separately.

## What counts

Meeting the target needs the window error, the stable fraction and the ranking accuracy together. Partial results are a stability window that matches the reference on held-out proposals, and a conductivity ranking that is correct for most pairs of known compounds.
