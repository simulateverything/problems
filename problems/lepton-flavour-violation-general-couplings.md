---
id: lepton-flavour-violation-general-couplings
title: Lepton-flavour-violating decay rates for arbitrary new couplings
short: Some new-physics models allow a muon or tau to change into another lepton, and this tool predicts the rates of those processes for any set of couplings.
field: particle
tags:
- lepton flavour violation
- muon decay
- tau decay
- new physics
- couplings
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Experimental limits on lepton-flavour violation could be turned into limits on a model's couplings in one step, for any model that generates them.
target:
- metric: Agreement of the predicted branching ratios of μ → eγ and τ → μγ with the published loop-level reference results for 10³ fresh coupling sets, measured as the maximum relative difference
  goal: ≤ 1 %
- metric: Agreement with the published reference expressions for the three-body decays, measured as the relative difference on 10³ fresh coupling sets
  goal: ≤ 1 %
- metric: Wall time for one set of couplings with all decay modes, one 64-core CPU node
  goal: ≤ 1 s
compute: A workstation and the published loop-level expressions for the decays. An attempt is a few months of work.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The muon and the tau are heavier cousins of the electron. In the Standard Model they do not change into one another, and the rates of processes such as the decay of a muon into an electron and a photon are predicted to be vanishingly small. Many new-physics models predict much larger rates, which makes these decays among the most sensitive tests of new physics.

The rates depend on the couplings of the new particles to leptons, and on the masses of the particles that run in the loop. Each model has its own set of expressions, and the same physics can be written in several equivalent ways. Errors in one term can change the result by a large factor.

The task is to build a tool that takes an arbitrary set of couplings and predicts the rates of the main lepton-flavour-violating processes, and that agrees with the published expressions on fresh coupling sets.

## Why it matters

Flavour and model-building physicists use these rates to test models with new lepton couplings. On day one, a group could enter the couplings of a model and see which decay limits it satisfies.

## The benchmark

Status: **needed**.

The reference is the published loop-level expressions for the processes, checked against published numerical results. Fresh coupling sets are drawn after the tool is frozen. The harness reports the branching ratios against the reference for each process, and the timing on one 64-core CPU node.

## What exists today

Public packages compute lepton-flavour-violating rates for a number of specific models, and the general expressions are known in the literature. A general tool for arbitrary couplings, checked against the published expressions across many coupling sets, is not yet common, and the treatment of some loop functions differs between papers.

## Where to start

Choose the simplest process, muon to electron and a photon, and implement its published expression for a few couplings. Check it against the published numerical result. Then add the other processes, and check the three-body decays against their reference expressions. Test the tool on coupling sets drawn after it is frozen, and time one set of couplings.

## What counts

A solution meets the target if all processes agree with the reference within 1 % and the timing goal is met. Partial credit is given for a tool that reproduces the radiative decays, with the three-body decays reported.
