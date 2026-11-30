---
id: ice-nucleation-dust-scheme
title: A predictive scheme for ice forming on mineral dust
short: A model that predicts when dust and other airborne particles start ice in clouds, using only inputs a climate model already has.
field: climate
tags:
- ice nucleation
- mineral dust
- mixed-phase clouds
- aerosols
- parameterization
difficulty: 80
benchmark: needed
status: open
reviewed: false
unlocks: Climate models could say how dust and soot change cold cloud ice and rain, instead of relying on one fixed guess.
target:
- metric: Ice-nucleating particle concentration against published laboratory chamber measurements, held-out campaigns (share of cases within a factor of 2)
  goal: ≥ 80 %
- metric: Onset temperature of ice formation, against measured curves (RMS error)
  goal: ≤ 1 K
- metric: Run time for 10⁶ grid columns, one 64-core CPU node
  goal: ≤ 10 min
compute: 'Mostly data work: fitting to published chamber data, then a few CPU-hours per test. The hard part is the data, not the compute.'
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Clouds at temperatures below freezing can hold liquid water without freezing. Ice starts only when a particle acts as a seed. Mineral dust, soot and biological particles can all do this, but each works at different temperatures and humidities.

Ice matters. It sets how long a cloud lasts, how much sunlight it reflects, and whether it rains or snows. Climate models still use simple schemes that were fitted to a small set of laboratory studies, and the results disagree widely.

This problem asks for a predictive ice nucleation scheme that uses the particle types and amounts a climate model already tracks. It should match held-out laboratory campaigns and be cheap enough to run in every grid column.

## Why it matters

Climate modellers and cloud physicists would use it on day one to test how dust changes precipitation and cloud brightness in cold regions. A tested predictive scheme would replace the guesses that now stand in for these processes.

## The benchmark

Status: **needed**.

The reference is published laboratory chamber data on ice nucleation by mineral dust, soot and biological particles. Campaigns are split by study: part is used for fitting and part is a hidden set kept back by the benchmark keepers, so the test checks transfer to a new lab and a new particle type. The harness reports the share of cases within a factor of 2, the onset temperature error and the cost on one 64-core CPU node.

## What exists today

Climate models use a few ice nucleation schemes. Several are empirical fits to a limited set of laboratory studies, and many depend only on temperature and supersaturation. Dust, biological particles and soot all matter, but their contributions are poorly constrained. Current fits work in the conditions they were built for and can disagree strongly elsewhere.

## Where to start

Collect the published chamber campaigns and tabulate them with the conditions and the particle types. Start by reproducing one standard fit on the held-out campaigns to see where it fails. Try a physically based form, such as a contact or immersion freezing model with a surface-area input, before adding free parameters. Keep the inputs to what a climate model tracks. Report uncertainty bands, not only a best fit.

## What counts

Meets the target if all three lines pass on the held-out campaigns. Partial credit for a scheme that beats the standard fit on held-out data for one particle type, or one that passes the accuracy line for a subset of conditions.
