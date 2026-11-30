---
id: glass-elastic-moduli-from-structure
title: Structure-based model for the elastic moduli of glasses
short: A model that predicts the stiffness of an oxide glass from its atomic structure, so that new glass compositions can be screened for stiff, strong materials.
field: materials
tags:
- glass
- elastic-moduli
- structure-property
- machine-learning
- mechanical-properties
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Glass designers could rank candidate compositions by stiffness before making them, which narrows the trial batches for strong cover glass and fibres.
target:
- metric: Young's modulus of held-out oxide glasses against measured values from published studies
  goal: Error ≤ 3 GPa
- metric: Ranking of held-out compositions by modulus, against measured ranking
  goal: Spearman ≥ 0.85
- metric: Time to predict the modulus of one glass model of 1000 atoms, one laptop CPU
  goal: ≤ 10 seconds
compute: A laptop for prediction. Structure models come from molecular simulations that are run once for each training glass.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The stiffness of a glass sets how it bends, how much it weighs for its strength and how it breaks. Cover glass for phones and fibres for composites are chosen partly by their stiffness. Modulus depends on the composition and on how the atoms are bonded in the network, and it is measured on bulk samples that take weeks to prepare.

Simulated structures can give the bond network, and a model could map the network to a modulus. Such a model needs a training set of measured moduli and structures from simulations, and it must be checked on compositions it has not seen. The structure step is the expensive part, which limits how many compositions can be used.

The ask is a model that takes a simulated oxide glass structure, or a composition with a quick structure estimate, and returns its Young's modulus, tested on held-out compositions against measured values.

## Why it matters

Glass developers for displays, fibres and protective covers would use it on day one. They would rank a list of candidate compositions by predicted stiffness, and send the top few to melting and measurement.

## The benchmark

Status: **needed**.

Reference data are measured Young's moduli of oxide glasses from published studies, and structures of the same glasses from molecular simulations with a published force field. The benchmark keepers hold back a held-out set of compositions that is not released. The harness reports the modulus error and the rank correlation on the held-out set, and times one prediction on a laptop CPU.

## What exists today

Empirical models of glass modulus, based on the sum of oxide contributions, are used widely and are simple to apply. They fail for compositions with unusual bonding. Structure-based models exist for some glass families, and they are often tested on random splits of a small data set. No open model is known to me that is tested on held-out compositions with a stated error for the structure step.

## Where to start

Compile measured moduli and composition data for oxide glasses from published studies. Compute a simple empirical estimate as a baseline. Then build a structure-based feature set from a simulated structure for each glass, and train a model. Test on held-out compositions, and report how much of the error comes from the structure step. Compare with the baseline on the same split.

## What counts

Meeting the target needs the modulus error, the rank correlation and the prediction time together. Partial results are a model that beats the empirical baseline on held-out compositions, and a ranking that is correct for one glass family.
