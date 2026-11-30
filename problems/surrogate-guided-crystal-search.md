---
id: surrogate-guided-crystal-search
title: Surrogate-guided crystal search that picks which candidates to relax
short: A search that uses a fast learned energy estimate to decide which candidate crystals deserve an expensive quantum relaxation.
field: materials
tags:
- crystal-structure-prediction
- surrogate-models
- machine-learning
- search
- active-learning
difficulty: 52
benchmark: needed
status: open
reviewed: false
unlocks: Structure searches could cover many more candidates for the same quantum budget, which makes unusual compounds practical to search.
target:
- metric: Share of 30 ternary compounds with known structures for which the search finds the reference lowest-energy structure within the budget
  goal: ≥ 70 %
- metric: Number of DFT relaxations used to reach that result, averaged over the 30 compounds
  goal: ≤ 300
- metric: Energy error of the surrogate on candidates it did not see in training, against DFT, mean absolute
  goal: ≤ 30 meV per atom
- metric: Wall time for the search loop excluding DFT, one H100 GPU
  goal: ≤ 24 h
compute: A few hundred DFT relaxations per compound, a CPU cluster for those, and one GPU for training the surrogate and generating candidates.
starting_points:
- name: PyXtal
  url: https://github.com/MaterSim/PyXtal
  note: Generates random symmetric candidate crystals to feed into the surrogate loop.
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Provides the DFT relaxations that label the selected candidates.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A crystal search spends most of its time relaxing candidates with quantum calculations, and most candidates are poor. A fast learned model that estimates the energy of a candidate before relaxation could filter them. The risk is that a surrogate trained on a few candidates can rank the true lowest structure badly, and so skip it.

This problem asks for a search loop in which a learned energy estimate proposes many candidates, a selection rule picks the most promising few for DFT relaxation, and the new results retrain the estimate. The loop should be tested on ternary compounds with known structures, and should reach the reference answer with a few hundred relaxations.

The difficulty is to balance exploring new structure types with exploiting what the surrogate already knows, without the surrogate fooling itself.

## Why it matters

Teams searching ternary compounds for new electrolytes or ceramics need many candidates for each composition but cannot afford thousands of relaxations. On day one they would run the loop on a composition of interest and get a ranked shortlist for experiment.

## The benchmark

Status: **needed**.

The benchmark uses 30 ternary compounds with known measured or published lowest-energy structures, and DFT settings fixed in advance. The surrogate is tested on candidates that it did not see during training, with errors compared against DFT. The benchmark keepers hold back 10 compounds, revealed after the method is frozen. Reference hardware is one H100 GPU for the surrogate and a CPU cluster for DFT.

## What exists today

Machine-learned potentials are increasingly used to pre-screen structures in searches, and several groups have combined evolutionary search with learned energies. Reported gains depend strongly on the chemistry and the amount of training data, and most studies test on families chosen by the authors. A surrogate-guided search with a shared, held-out benchmark for ternary compounds is not yet established.

## Where to start

Begin with ten ternary compounds and a random-sampling baseline, recording how many DFT relaxations each needs. Add a learned energy model trained on the first relaxations, and use it to rank new candidates. Select the top few with a rule that keeps some diversity of symmetry. Retrain after each round. Compare the number of relaxations with the baseline, and report the surrogate's error on unseen candidates.

## What counts

A solution meets the target if at least 70 % of the held-out compounds reach the reference structure with at most 300 relaxations on average, and the surrogate error goal holds. Partial credit goes to a loop that beats the random-sampling baseline on the same budget, even if it does not reach the full target.
