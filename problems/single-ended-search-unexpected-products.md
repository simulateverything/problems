---
id: single-ended-search-unexpected-products
title: Single-ended search for unexpected reaction products
short: A method that starts from one reactant alone and searches for products and barriers that a chemist would not have guessed.
field: chemistry
tags:
- reaction discovery
- transition states
- unexpected products
- reaction pathways
- search
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Chemists could test a reactant for unexpected reactions before running an experiment, instead of relying on the products they thought of first.
target:
- metric: 'Recall: fraction of known reactions with unexpected products in a held-out benchmark set that the search finds from the reactant alone'
  goal: ≥ 70% of known reactions
- metric: Barrier error for the reactions found, versus high-level reference barriers, held-out set
  goal: ≤ 3 kcal/mol
- metric: Quantum calculations used per small molecule search of 15 heavy atoms, one 32-core CPU node with a semi-empirical or learned screen
  goal: ≤ 2000 calls and ≤ 24 h
compute: Several CPU-months to build and test the search and the screening steps. Each full search for a 15-heavy-atom reactant takes hours to a day.
starting_points:
- name: xtb
  url: https://github.com/grimme-lab/xtb
  note: Open semi-empirical code that can screen many candidate pathways cheaply before quantum checks.
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library for driving the search and for transition-state tools.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most reaction searches start from a reactant and a product that a chemist has in mind. Many real reactions surprise the chemist, because the product or the route is one nobody thought to try. Finding these needs a search that starts from the reactant alone and explores the possible bond changes and rearrangements.

The problem is to build a search that, given only a reactant structure, finds the reactions it can undergo, together with their transition states and barriers. The search must cover reactions that a chemist would not guess, and must be checked on a held-out set of known unexpected reactions so that its recall can be measured.

Such a search would give experimental chemists a list of plausible surprise reactions to test first.

## Why it matters

Process and safety chemists need to know what a molecule can do under heat or in a mixture before it is scaled up. On day one, a team could search a candidate intermediate for reactions that would produce a hazardous product, and check the most likely ones in the lab.

## The benchmark

Status: **needed**.

The benchmark is a set of known reactions with unexpected products, collected from published studies before the search is frozen, with reference barriers from high-level calculations. A held-out set of reactants is chosen once by the benchmark keepers and never used in tuning. The harness reports recall, barrier errors and the quantum cost on that set, timed on one 32-core CPU node.

## What exists today

Automated reaction search tools exist for small molecules, and they find many known reactions. Their recall for unexpected products is often low, and they produce many candidate pathways that are never checked. The quantum cost of confirming each candidate is high, and the search can run for days.

## Where to start

Begin with a small reactant set where the unexpected products are known. Run a cheap semi-empirical search, count the candidates, and measure how many of the known products appear. Add a learned or quantum screen to reduce the candidates, then check the barriers of the survivors. Track the recall and the number of quantum calls at each stage.

## What counts

A submission meets the target if recall is at least 70% on the held-out known reactions, barriers are within 3 kcal/mol, and each 15-heavy-atom search uses at most 2000 quantum calls and finishes in 24 hours on one 32-core node. Partial credit goes to a search that finds half the known reactions on a small set and to a clear count of quantum calls per reaction found.
