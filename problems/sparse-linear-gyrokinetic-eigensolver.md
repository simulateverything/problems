---
id: sparse-linear-gyrokinetic-eigensolver
title: Sparse eigensolver for linear gyrokinetic instabilities on one GPU
short: A fast tool that finds the growth rates of the small swirls that seed fusion turbulence, using one graphics card instead of a cluster.
field: plasma
tags:
- gyrokinetics
- eigenvalue
- sparse linear algebra
- gpu
- stability
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Linear stability could be mapped across a whole grid of plasma settings in an afternoon, to find the regions that need full simulation.
target:
- metric: Most unstable eigenvalue (growth rate and frequency) vs GS2, relative difference, on 20 benchmark cases
  goal: ≤ 1 %
- metric: Wall time for one full eigenvalue solve at the benchmark resolution, one H100 GPU
  goal: ≤ 30 s
- metric: Residual of the computed eigenpair, relative, on all benchmark cases
  goal: ≤ 10⁻⁸
compute: One GPU for development and timing. Reference eigenvalues come from GS2 on a CPU cluster, and can be regenerated for new cases.
starting_points:
- name: GENE
  url: https://genecode.org
  note: A second reference code for linear eigenvalues on the same inputs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Before a turbulence code runs for hours, it helps to know which small swirls grow fastest. That question is a linear eigenvalue problem. The answer is a growth rate and a frequency for each unstable mode, found by solving a large, sparse matrix problem that gyrokinetic codes build from the plasma settings.

The matrix can be very large, and the most unstable mode is often one of many close eigenvalues. Standard iterative methods can converge slowly or to the wrong one, and the codes that use them often need a cluster to get a clean answer.

The problem asks for a solver that finds the most unstable mode accurately and fast, on one GPU, and matches a reference code on a set of benchmark cases.

## Why it matters

Scan groups use linear growth rates to decide where a full nonlinear run is worth doing. On day one, a group could screen thousands of plasma settings by linear stability and send only the risky ones to the nonlinear code.

## The benchmark

Status: **needed**.

The reference is the linear eigenvalue from GS2 and GENE for a set of 20 standard and shaped cases, generated before the solver is frozen and then held out. Ten further cases are generated after the solver is frozen and are used only for the final score. The harness reports growth rate and frequency errors and the eigenpair residual.

Timing is measured on one H100 at the resolution the benchmark fixes, and the wall time includes building the matrix.

## What exists today

GS2, GENE and GKW each solve the linear problem with their own methods, and they agree well on common cases. Their solvers are built for clusters and general use, and the GPU versions cover only part of the code. Standard sparse eigensolver libraries exist, but applying them to the gyrokinetic matrix without tuning often gives slow or inaccurate results on the most unstable mode.

## Where to start

Start with one benchmark case and check that you find the same most unstable mode as GS2. Use a shift-and-invert or a Krylov method with a good starting guess from a cheap coarse solve. Then test on the full benchmark list. Profile where time goes, since building the matrix may cost as much as the solve. Record every case where the solver picks a different mode, and explain why.

## What counts

A solver that meets the growth rate, timing and residual targets on the held-out cases meets the problem. Partial credit goes to a correct solver on the first 20 cases only, or to a fast solver that matches the growth rate but not the frequency.
