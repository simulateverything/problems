---
id: carbonated-drink-bubble-growth-model
title: A fast model of bubbles growing in a fizzy drink
short: A computer model of how gas bubbles form and grow in a carbonated drink after the bottle is opened.
field: soft-matter
tags:
- bubbles
- carbonation
- nucleation
- diffusion
- beverages
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Drink makers could predict how a bottle will fizz and foam at the pour, and test a change to the recipe or the glass without a tasting panel.
target:
- metric: Bubble radius versus time for one nucleation site, against a trusted full partial-differential-equation solver for the same gas diffusion and growth model, relative error
  goal: ≤ 3 %
- metric: Total dissolved gas remaining after 60 s of growth, against the same reference solver on 100 fresh random sets of nucleation sites, one laptop CPU
  goal: Within 2 % in every case
- metric: Wall time for 10 000 nucleation sites over 60 s of simulated growth, one laptop CPU
  goal: ≤ 10 s
compute: A laptop CPU is enough. One run takes seconds. The work is mostly in writing a correct and stable time-stepping scheme and in checking it against the reference.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a sealed bottle of soda is opened, the dissolved carbon dioxide comes out of solution. It forms bubbles at small flaws on the glass and in tiny gas pockets in the liquid. Each bubble grows by taking gas from the liquid around it, and the rate depends on how much gas is left, how fast it diffuses, and the surface tension that holds the bubble back.

The physics is well known for a single bubble, and there are published growth laws for the simple case. The difficulty is in the population. Many sites nucleate at different times and interact through the shared pool of dissolved gas. Full numerical solutions of the diffusion problem are accurate but too slow to run for many sites and many recipes.

The ask is a fast solver for the whole population that tracks bubble count, size and the remaining dissolved gas. It should match a trusted full diffusion solver to a few percent on small cases and stay correct when the sites are dense.

## Why it matters

Beverage scientists and packaging teams would use it on day one to compare recipes for gushing and foam, and to check how a change to a glass surface or a pour habit affects the head of foam.

## The benchmark

Status: **needed**.

The reference is a full diffusion solver for the coupled bubble growth problem, run on a fine radial grid. Test cases are 100 random sets of nucleation sites, generated after the solver is frozen, with varied site density, initial supersaturation and surface tension. The harness compares bubble radius histories and the final dissolved-gas inventory, and reports wall time on the reference laptop. Each case is checked against the reference, not against any tuned parameter.

## What exists today

Single-bubble growth laws are established and are fast to evaluate. Full diffusion solvers handle the coupling between bubbles, but they are slow for large populations and are rarely shared as reusable code. Most published work on drink foaming is empirical. A reusable open population model with a validated gas balance is not widely available.

## Where to start

Start from the single-bubble growth law and extend it to a population by solving the shared dissolved-gas balance on a coarse radial grid. Use an adaptive time step, since the growth rate changes sharply early on. Check against the full reference on single sites first, then on small clusters, before testing dense populations. Keep the nucleation rule as a separate input so that it can be fitted to different glasses.

## What counts

A model that meets all three lines earns full credit. Partial credit goes to a correct single-site model that meets the first line, or to a population model that matches the reference but misses the timing line.
