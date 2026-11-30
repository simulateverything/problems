---
id: cluster-model-convergence-catalysts
title: Automated cluster models for homogeneous catalysts with checked convergence
short: Builds the smallest reliable model of a homogeneous catalyst automatically, and checks that making it bigger does not change the answer.
field: chemistry
tags:
- homogeneous-catalysis
- cluster-model
- convergence
- automation
- catalyst-design
difficulty: 36
benchmark: needed
status: open
reviewed: false
unlocks: Catalysis teams could compare many catalyst designs on a common footing, with each model shown to be large enough for the question asked.
target:
- metric: Mean absolute error of reaction barriers vs high-level reference calculations on the full catalyst, held-out catalysts
  goal: ≤ 2 kcal/mol
- metric: 'Pass/fail: the tool reports the convergence of the barrier with model size and flags models that have not converged'
  goal: 'Yes'
- metric: Wall time for model building and convergence check for a 100-atom catalyst, one 32-core CPU node
  goal: ≤ 1 day
compute: Each catalyst needs a series of calculations on models of growing size, with the largest near the cost of the full system. Several CPU-days per catalyst is a realistic scale.
starting_points:
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open-source quantum chemistry code that can run the series of model calculations.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A homogeneous catalyst is a metal complex that works in solution. Its full structure is often too large for accurate calculations, so chemists cut it down to a model. The cut can change the answer. Removing a bulky ligand group can shift a barrier by several kcal/mol, which is more than the difference between designs being compared.

The cut is usually chosen by hand, with little check on whether the model is large enough for the question.

The task is to build a tool that generates a series of catalyst models of growing size, checks how the barrier converges, and reports whether each model is adequate, tested on held-out catalysts against full-size references.

## Why it matters

Catalyst designers would use it on day one to make sure that a comparison of ligands is fair. A model that has been checked for convergence is much more useful than one chosen by intuition.

## The benchmark

Status: **needed**.

Reference data are barriers from published high-level calculations on full-size homogeneous catalysts, and measured turnover data where available. The benchmark keepers hold out catalysts not used in tuning the model-building rules. The harness reports barrier error against the full-size reference and checks the convergence flag on the stated CPU node.

## What exists today

Cluster models are standard in computational catalysis, and most groups check convergence by hand for a few systems. Automated model building exists in some research tools. Convergence checks are rarely reported in a standard way, and held-out tests against full-size references are uncommon.

## Where to start

Start with a set of homogeneous catalysts where a full-size barrier has been published. Build a series of models by removing ligand groups in a fixed order. Compute the barrier for each model and find where it converges. Test the convergence rule on catalysts held out from the design of the series. Report the convergence point for each catalyst.

## What counts

Meets the target if the barrier, flag and timing lines all hold on held-out catalysts. Partial credit goes to a tool that flags unconverged models correctly, even if the barrier error misses target.
