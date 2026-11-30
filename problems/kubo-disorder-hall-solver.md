---
id: kubo-disorder-hall-solver
title: A disorder-averaged Hall conductivity solver for correlated metals
short: A solver that computes the Hall response of an interacting metal with realistic disorder, averaged over many random samples.
field: quantum-matter
tags:
- hall conductivity
- disorder
- kubo formula
- anomalous hall
- correlated metal
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: Hall measurements on dirty correlated materials could be interpreted with a theory that keeps both interaction and disorder.
target:
- metric: Hall conductivity vs exact disorder-averaged calculation on a 12-site cluster, averaged over 200 disorder realisations, relative error
  goal: ≤ 5 %
- metric: Agreement with a converged reference on a 2D lattice of 64 × 64 sites, relative error in the Hall angle
  goal: ≤ 5 %
- metric: Wall time for 100 disorder realisations on a 64 × 64 lattice, one H100 GPU
  goal: ≤ 24 h
compute: Many random disorder samples, each needing a large linear solve or a Kubo sum. A GPU is useful for the lattice runs, and the reference needs a cluster.
starting_points:
- name: Kwant
  url: https://kwant-project.org
  note: Open tools for quantum transport with disorder, useful for non-interacting checks.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The Hall conductivity of a metal depends on its band structure, on its disorder, and on interactions between its electrons. In real materials, disorder is always present, and it can change the sign and size of the Hall response. Interactions make this worse, because the disorder and the interactions both bend the answer.

Computing this requires averaging the Kubo response over many disorder samples, while handling the interactions consistently. Non-interacting calculations are routine, but the interacting case is costly and approximations can give very different signs.

The task is a solver that computes the disorder-averaged Hall conductivity of an interacting lattice model. It should be checked against exact averages on small clusters, and should agree with a converged reference on larger lattices.

## Why it matters

Researchers who measure Hall effects in dirty or correlated materials need a theory for the interacting, disordered case. A solver gives a check on whether a measured Hall response is consistent with the model they hold.

## The benchmark

Status: **needed**.

Reference data come from exact disorder-averaged calculations on a 12-site cluster, averaged over 200 samples, and from a converged reference on a 64 by 64 lattice. The benchmark uses disorder strengths and interaction values fixed after the code is frozen, plus a second set of samples kept back for the final check. The harness reports the averaged Hall conductivity error, the Hall angle error, and the wall time for 100 samples.

## What exists today

Non-interacting disorder-averaged Hall calculations are standard and well tested. Interacting Kubo calculations with simple disorder treatments exist, but the averaging is often limited to small samples. Converged results for interacting disordered lattices at useful sizes are scarce.

## Where to start

- Reproduce the non-interacting disorder-averaged Hall conductivity on a small lattice.
- Add interactions on a 12-site cluster, and compare with the exact averaged result.
- Build a GPU version of the disorder sampling, and check convergence in the number of samples.
- Test on a 64 by 64 lattice against the converged reference.

## What counts

Meeting the cluster and lattice targets on the held-out samples earns full credit. A solver that is correct for non-interacting disorder and for the cluster earns partial credit.
