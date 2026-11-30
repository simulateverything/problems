---
id: mixed-precision-solver-double-accuracy
title: Low-precision linear solver that keeps double-precision accuracy
short: A way to run most of a solver in cheap low-precision arithmetic while still returning answers as accurate as full double precision.
field: methods
tags:
- mixed-precision
- linear-solver
- floating-point
- gpu
- accuracy
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Codes could run their heaviest linear algebra much faster on modern graphics cards without giving up the accuracy their results need.
target:
- metric: Relative solution error against a double-precision LU reference on 20 held-out dense and sparse matrices with condition numbers up to 10⁷
  goal: ≤ 10⁻¹⁰
- metric: Wall time for a dense 50,000 × 50,000 solve, one H100 GPU, as a ratio to a full double-precision solve on the same GPU
  goal: ≤ 0.5
- metric: 'Correct failure reports on held-out matrices the method cannot solve: share of such matrices flagged as failed'
  goal: = 100%
- metric: Licence of the code
  goal: OSI-approved, builds from source
compute: One H100 GPU for benchmarks. A dense 50,000 × 50,000 matrix needs about 20 GB of memory in double precision.
starting_points:
- name: LAPACK
  url: https://www.netlib.org/lapack
  note: A reference dense linear algebra library, the accuracy baseline for double-precision solves.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Computers store numbers with a fixed number of digits. Double precision uses 64 bits and is the default in scientific codes. Single precision uses 32 bits and halves memory traffic, and on modern graphics cards half-precision and similar formats can run faster again. The catch is accuracy. A solver run entirely in low precision can lose most of its digits, especially on matrices that are nearly singular.

Mixed-precision methods do most of the work in low precision and correct the answer using a few residuals computed in double precision. This works well for moderately conditioned problems, and can fail on very ill-conditioned ones, where the low-precision factorisation is too rough to correct. Choosing the precision for each step, and detecting when a method will fail, is the hard part.

The problem asks for a mixed-precision linear solver that returns double-precision-accurate answers on hard test matrices, reports failure honestly, and runs clearly faster than a full double-precision solve on one graphics card.

## Why it matters

Scientists and engineers who solve dense or sparse systems inside their codes use these solvers hundreds or thousands of times per run. On day one, a group would switch their solver to the mixed-precision version, check that the answers still match their double-precision results to the tolerance they need, and time a full production run.

## The benchmark

Status: **needed**.

The reference is a full double-precision LU factorisation, computed with LAPACK routines on the same matrices. The benchmark uses 20 test matrices, dense and sparse, with condition numbers up to 10⁷, drawn from public sparse matrix collections and synthetic generators. Ten of them are held out: the benchmark keepers release them only after the code is frozen. The harness reports relative solution error, the time ratio against double precision on one H100 GPU, and whether the method reports failure when it cannot converge.

## What exists today

Iterative refinement with mixed precision is established in dense linear algebra, and libraries offer mixed-precision solvers for common cases. These work well for moderate conditioning and can fail on harder problems. Automatic precision choice for sparse problems is less mature, and few open tools report failure detection across a wide test set.

## Where to start

Start with dense iterative refinement: factorise in single precision, compute residuals in double, and check convergence on well-conditioned matrices. Add a condition estimate so the solver can report when it will not converge. Move to sparse systems with a preconditioner computed in low precision. Use the held-out matrices only at the end. Log the precision used at each step, so failures can be explained.

## What counts

Meeting the accuracy and speed lines earns full credit, and a correct failure report on a matrix the method cannot solve also counts. Partial credit goes to a dense solver that meets the accuracy line, or a sparse solver that meets accuracy on matrices below 10⁵ unknowns.
