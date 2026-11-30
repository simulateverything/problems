---
id: enzyme-mutant-barrier-screening
title: Predicting how enzyme mutations change reaction barriers
short: Estimates how much a single change to an enzyme's amino acids speeds up or slows down its reaction, so that protein designers can choose which mutants to make.
field: chemistry
tags:
- enzyme-design
- mutations
- qm-mm
- barriers
- protein-engineering
difficulty: 76
benchmark: needed
status: open
reviewed: false
unlocks: Protein engineers could rank hundreds of possible mutations by their predicted effect on the reaction before making any of them in the lab.
target:
- metric: Mean absolute error of barrier changes vs measured changes in held-out single-point mutants of catalytic enzymes
  goal: ≤ 1.5 kcal/mol
- metric: Correct direction of change (increase or decrease) for held-out mutants relative to the wild type
  goal: ≥ 80% of mutants
- metric: Wall time for barrier estimates for 100 mutants of a 15,000-atom enzyme, one 64-core CPU node
  goal: ≤ 1 week
compute: Each mutant needs a setup and a barrier estimate with QM/MM, plus sampling for the protein. A screen of a hundred mutants is a week-scale job on a CPU node.
starting_points:
- name: CP2K
  url: https://github.com/cp2k/cp2k
  note: Open-source code with QM/MM options that could run the barrier estimates.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Enzymes can be changed by swapping single amino acids, and some swaps make a reaction faster or slower. Protein engineers want to know which swaps help before they make them, since each mutant costs time and money to produce and test.

QM/MM barrier estimates can give that information, but each mutant needs its own setup and sampling, and the changes in barrier are often small compared with the errors of a single calculation.

The task is to build a screen that estimates barrier changes for single mutants of a catalytic enzyme, tested on mutants held out from tuning, with both error and direction of change reported.

## Why it matters

Protein engineers working on industrial enzymes and drug-target enzymes would use it on day one to choose a short list of mutants. A good list saves many rounds of expression and testing.

## The benchmark

Status: **needed**.

Reference data are measured changes in rate or barrier for single mutants of catalytic enzymes, from published enzyme kinetics. The benchmark keepers hold out mutants and enzymes not used in tuning the protocol. The harness reports the error and the direction accuracy on the stated CPU node.

## What exists today

QM/MM barrier estimates for enzyme mutants are done in research studies, one mutant at a time. Direction of change is often right for simple cases, but the errors on small changes are large. Few open tools screen many mutants with a common protocol, and held-out tests are rare.

## Where to start

Start with one enzyme where a dozen single mutants have measured rate changes. Build the QM/MM model for the wild type and each mutant with one fixed protocol. Compare the predicted and measured changes. Then test on mutants of a second enzyme held out from the protocol. Report the error for mutants far from the active site separately.

## What counts

Meets the target if the error, direction and timing lines all hold on held-out mutants. Partial credit goes to a protocol that gets the direction right for most mutants of one enzyme, with that enzyme named.
