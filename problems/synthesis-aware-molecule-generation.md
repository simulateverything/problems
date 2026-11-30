---
id: synthesis-aware-molecule-generation
title: Generated molecules that come with a realistic route to make them
short: A molecule generator that only proposes structures for which a practical synthesis route can be found.
field: biology
tags:
- generative chemistry
- synthesis planning
- retrosynthesis
- molecules
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Chemists could judge a generated molecule by its likely cost and steps, and stop ordering structures that no lab can make in a reasonable time.
target:
- metric: Fraction of generated molecules for which a route is found by a retrosynthesis planner with at most 6 steps, held-out evaluation
  goal: ≥ 80%
- metric: Agreement of the generator's predicted route difficulty with the planner's route length, on held-out molecules
  goal: Spearman ρ ≥ 0.7
- metric: Time to generate and route-check 1,000 molecules, one H100 GPU plus one 32-core CPU node
  goal: ≤ 24 h
compute: Training the generator and the route model needs thousands of GPU-hours. Route checking of each candidate takes minutes on a CPU node.
starting_points:
- name: AiZynthFinder
  url: https://github.com/MolecularAI/aizynthfinder
  note: Open retrosynthesis planning tool that can check whether a route exists.
- name: RDKit
  url: https://www.rdkit.org
  note: Open cheminformatics toolkit for reaction templates and molecule handling.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A new molecule is only useful if someone can make it. Many generated structures look attractive but need unusual starting materials or long, low-yield routes. Chemists judge this by hand, and that judgement is slow. A generator that ignores it produces a long list of candidates that most labs will never order.

Route planning is a search over reaction steps, and it is fast enough to check many molecules, but it depends on the reaction templates and the stock of starting materials it knows about. A route found by a planner is not always one a chemist would choose, so the planner's answer is a proxy, not the truth.

The problem asks for a generator that proposes molecules together with a route to make them, checked by an open planner. It should favour molecules that are easy to make, keep novelty, and report which steps are most uncertain. The route checks should agree with expert ratings on a held-out set.

## Why it matters

Medicinal chemists and process groups use synthesis-aware generation to focus their effort on molecules they can actually make. On day one, a team would generate candidates around a lead, drop the ones with no short route, and send the rest to a chemist for review.

## The benchmark

Status: **needed**.

Reference routes come from published reaction datasets and from route lengths found by an open planner on a fixed stock list. Expert difficulty ratings for a held-out molecule set are the second reference. Molecules are held out by scaffold, and a blind set generated after the code is frozen gives the final score. The harness reports route success, rank agreement with the reference route length, and runtime on one H100 GPU and one 32-core CPU node.

## What exists today

Open retrosynthesis planners can find routes for many drug-like molecules, and some generators are coupled to them. Route success depends strongly on the stock list and the reaction templates, so results from different tools are hard to compare. Routes found automatically are often not the ones chemists would pick, and few studies test generators against expert ratings.

## Where to start

Couple a generator to an open retrosynthesis planner, and use the route length as a reward or a filter. Fit a simple difficulty model on the planner's outputs and check it against expert ratings. Fix the stock list and template set for all runs. Report the uncertain steps for each route, so that a chemist can check the weakest one first.

## What counts

Full credit needs the route success, rank agreement and runtime targets on the blind set. Partial credit goes to a generator that meets the route success target with a fixed stock list, and reports its agreement with expert ratings even if the rank target is missed.
