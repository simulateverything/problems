---
id: nickelate-superconductor-screening-tool
title: A screening tool for nickelate superconductor candidates
short: A tool that flags which nickelate compounds have the electronic features linked to superconductivity, so that synthesis can focus on the best candidates.
field: quantum-matter
tags:
- nickelates
- superconductivity
- screening
- electronic-structure
- materials-discovery
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Materials groups could rank new nickelate structures for superconducting potential before synthesis, which is slow and costly for these compounds.
target:
- metric: Agreement with the reported superconducting or non-superconducting status of 30 held-out nickelate compounds, fraction correct
  goal: ≥ 80%
- metric: Predicted band feature (the d-orbital character at the Fermi level) against a converged reference calculation, absolute error
  goal: ≤ 0.05
- metric: Wall time per compound on top of a density functional calculation, one 32-core CPU node
  goal: ≤ 6 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Hours per compound on one CPU node, after the density functional step.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: The open density functional code that gives the band structure used for the screen.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Nickelates with a structure related to copper oxides have been found to superconduct, and this has opened a new family to study. Their electronic structure, especially the character of the nickel orbitals at the Fermi level, is linked to whether they superconduct. The link is not yet a simple rule, and many compounds have not been tested.

Synthesising and measuring these compounds is slow. A fast electronic structure screen could reduce the number of attempts, but it must be checked against known cases, including those that do not superconduct.

The task is to build a screening tool that takes a nickelate structure, computes the electronic features linked to superconductivity, and flags the candidates. It must agree with the reported status of held-out compounds, including the non-superconducting ones.

## Why it matters

Synthesis chemists and materials physicists working on nickelates would use it on day one to choose which new structures to make, from a long list of possibilities.

## The benchmark

Status: **needed**.

The reference is the reported superconducting or non-superconducting status of 30 nickelate compounds from the published literature. The benchmark keepers choose the held-out set after the tool is frozen, and the reference band features come from a converged calculation with the same settings. Reference hardware is one 32-core CPU node. The harness reports the classification accuracy, the feature error and the run time.

## What exists today

Electronic structure calculations for nickelates are published, and the orbital features near the Fermi level have been discussed in several studies. A simple, validated screen that works across families is not established. Results depend on the functional and on the treatment of correlations.

## Where to start

Compute the band structure and orbital character of one known superconducting nickelate, and check the feature against the published value. Add a few non-superconducting reference compounds and find a threshold that separates the two groups. Test the threshold on a training split, then run the held-out compounds with fixed settings.

## What counts

Meets the target if the accuracy, feature error and time lines hold on the held-out compounds. Partial credit goes to a feature that separates the known superconducting and non-superconducting compounds in a training set and to a feature error within 0.1 on one held-out compound.
