---
id: dmft-impurity-solver-benchmark-suite
title: A shared benchmark suite for DMFT impurity solvers
short: One test set and one scoring tool that let anyone check a dynamical mean-field impurity solver against trusted answers.
field: quantum-matter
tags:
- dmft
- impurity-solver
- benchmark
- hubbard-model
- many-body
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Solver developers could compare their codes on equal terms, and users could choose a solver based on evidence rather than reputation.
target:
- metric: Largest error in the local Green's function on Matsubara frequencies, against exact diagonalization, 4-site Hubbard impurity model
  goal: ≤ 10⁻³
- metric: Wall time for one full DMFT loop on a 3-orbital model, one 32-core CPU node
  goal: ≤ 30 min
- metric: Number of independent open solver codes that run the harness unmodified, with results in one report
  goal: ≥ 3
- metric: Licence of the harness and reference data
  goal: OSI-approved, builds from source
compute: A few CPU-days to generate reference data and run several solvers. The harness itself is modest code.
starting_points:
- name: TRIQS
  url: https://github.com/TRIQS/triqs
  note: A widely used open toolkit for many-body calculations, with DMFT tools built on it.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Dynamical mean-field theory, or DMFT, is a standard way to treat electrons that strongly repel each other. It works by replacing the whole solid with a single atom placed in a bath of other electrons. The hard part is solving that atom, which is called the impurity solver. Several open solvers exist, and each uses a different numerical trick.

The trouble is that there is no common way to check them. Each group tests its own code, often on its own cases, and results are hard to compare across codes. A wrong solver can still produce a smooth, plausible curve.

The task is to build a shared benchmark. It needs a small set of impurity models with exact answers, a common input format, and a scoring tool that reports errors and run times. A good result is one that three or more independent codes can run without changes.

## Why it matters

Developers of DMFT codes would use this on day one to find bugs and to show that their solver is accurate. Materials researchers choosing a solver for a project would use the scores to decide which code to trust.

## The benchmark

Status: **needed**.

Reference answers come from exact diagonalization on small impurity models, where the result is exact up to numerical precision. Larger cases use a slower, trusted reference code run on parameter sets that are chosen by the benchmark keepers after the harness is frozen, so solver authors cannot tune to them. The reference hardware is one 32-core CPU node. The harness measures the largest error in the Green's function and the wall time for each case.

## What exists today

Several open solver codes are in use, and most come with some tests. There is no common public suite that many codes run in the same way. Comparisons in papers are usually made by hand, case by case, and the cases differ between papers.

## Where to start

Collect a set of impurity models with exact answers, such as 2 to 4 sites, and add a few models with known analytic limits. Define a plain input format and a scoring script that outputs the error and run time for each case. Ask the developers of two or three open solvers to run it, and fix the format until all of them can. Freeze the set and publish the scoring rules before adding harder, larger cases.

## What counts

Meets the target if the harness runs on at least three independent solvers and meets the error and time lines. Partial credit goes to a working harness with exact reference data that one solver can run.
