---
id: species-range-shift-dispersal-model
title: Species range shift model with dispersal and climate
short: A model that predicts where a species can spread as the climate changes, including how fast it can move and what blocks it.
field: populations
tags:
- range-shift
- species-distribution
- dispersal
- climate
- ecology
difficulty: 66
benchmark: needed
status: open
reviewed: false
unlocks: Conservation planners could map which protected areas a species will reach by mid-century, and where wildlife corridors would help most.
target:
- metric: 'Agreement with observed range boundaries for 40 species at held-out sites: area under the ROC curve for present/absent predictions'
  goal: ≥ 0.85
- metric: 'Agreement with observed expansions of newly suitable areas over 50 years, from an independent set of records: rank correlation with observed spread rates'
  goal: ≥ 0.6
- metric: Wall time for 100 species on a 1 km grid over a continent for 100 years, one H100 GPU
  goal: ≤ 4 h
- metric: Licence of the code
  goal: OSI-approved, builds from source
compute: One GPU for the simulation runs and a CPU for data preparation. The inputs are public species occurrence records and gridded climate projections, which take substantial storage.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Species live where the climate suits them, and they can only move as fast as they can disperse. As temperatures change, many species must shift their ranges toward cooler places or higher ground. A species that cannot keep up may shrink, or lose its suitable habitat altogether. Planners need to know which species will be able to move, and where they will end up.

Most range models use only where species are found today and assume they can reach any suitable place immediately. That skips dispersal, barriers such as roads and rivers, and the slow buildup of populations. The result can be too optimistic or too pessimistic, depending on the species. Dispersal models that include these effects are slow, because each species must be tracked across a landscape year by year.

The problem asks for a range model that includes dispersal and barriers, predicts present-day range boundaries at held-out sites, and reproduces observed expansion rates for species it was not fitted to.

## Why it matters

Conservation planners and land managers use these models to decide where to protect land and build wildlife corridors. On day one, a planner would run the model for a focal set of species under two warming scenarios and compare where each one could reach within the planning horizon.

## The benchmark

Status: **needed**.

The reference is measured species occurrence records for 40 species across a continent, paired with gridded climate data for past and present periods. Models are fitted on one period and scored on sites and years held out by the benchmark keepers, who release the held-out data only after the code is frozen. Observed expansion rates come from a separate, independent set of records, also held out. The harness reports area under the ROC curve, expansion rank correlation and wall time on one H100 GPU.

## What exists today

Correlative species distribution models are the most common tool. They are quick and widely used, but they assume species are in equilibrium with climate and ignore dispersal. Process-based and hybrid models add dispersal and population growth, and some have been applied to whole continents, but they are harder to set up and fit. Few have been tested against independent observed expansions.

## Where to start

Begin with a correlative model fitted to present-day records, and score it on held-out sites to get a baseline. Then add a simple dispersal kernel and a population growth term, and test whether predicted expansion matches the observed records. Add barriers from a land-cover map and check each one separately. Use a GPU to run many species at once, since each species' run is independent. Keep the held-out sites out of all tuning.

## What counts

Meeting all three accuracy and speed lines earns full credit. Partial credit goes to a model that meets the area under the curve line on held-out sites but misses the expansion line, or that runs within the time line on fewer species.
