---
id: nonlinear-turbulence-statistical-convergence-tool
title: Automatic test for when a turbulence run has reached steady averages
short: A tool that decides when a fusion turbulence simulation has run long enough for its heat-flux averages to be trusted, and stops it then.
field: plasma
tags:
- gyrokinetics
- statistics
- convergence
- time averaging
- workflow
difficulty: 26
benchmark: needed
status: open
reviewed: false
unlocks: Scans could stop each run as soon as its answer is settled, instead of using a fixed and often wasteful run length.
target:
- metric: Heat flux average from the stopped run vs the same average from a much longer run, relative difference, on 50 test cases
  goal: ≤ 3 %
- metric: Fraction of runs that stop too early (average off by more than 10 %), on the test cases
  goal: ≤ 2 %
- metric: Saving in simulated time vs a fixed run length that meets the same accuracy, on one H100 GPU
  goal: ≥ 30 %
compute: A small amount of CPU time for the test. The test cases reuse long reference runs that exist or can be generated on a cluster.
starting_points:
- name: GENE
  url: https://genecode.org
  note: Produces the long runs that the stopping rule is checked against.
- name: GX
  url: https://bitbucket.org/gyrokinetics/gx
  note: A GPU-native code whose output format can be read by the test harness.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A nonlinear turbulence run starts from a calm state, passes through a transient, and then fluctuates around a steady average. The heat flux is only useful once the average has settled. Most researchers pick a run length by habit, which means some runs stop too early and others run far past the point where they could have stopped.

The average is noisy, and its error depends on how long the signal is correlated with itself. A rule that looks at the running average can be fooled by a slow drift or a long pause in the turbulence, and stopping too early gives a wrong answer that looks confident.

The problem asks for a stopping rule, with a clear error estimate, that ends each run as soon as the heat flux average is reliable.

## Why it matters

Anyone running a parameter scan pays for each simulated time unit. On day one, a scan could save much of its compute by stopping each run at the right time, and report an honest error bar for every point.

## The benchmark

Status: **needed**.

The test set is 50 nonlinear runs with long reference histories, produced before the rule is frozen, plus 20 further runs produced after it is frozen and held out. For each run, the harness applies the rule to the early part of the history, then compares the stopped average to the long-run average. It reports error, the rate of early stops, and the time saving on one H100 GPU.

## What exists today

Practitioners usually inspect the time traces by eye, or run for a fixed length chosen from experience. Some codes report simple averages and standard errors that assume the samples are independent, which they are not. Formal stopping rules for correlated turbulence signals exist in other fields, but they have not been checked on a broad set of gyrokinetic runs.

## Where to start

Start with the time history of one heat flux and estimate the correlation time. Build a stopping rule that uses the estimated error, not the raw spread of the signal. Test it on a handful of runs first, including ones with slow drifts. Then run the full held-out set. Report every run where the rule stopped early, and say what the trace looked like.

## What counts

A rule that meets the error, early-stop and time-saving targets on the held-out runs meets the problem. Partial credit goes to a rule that is accurate on the 50 test runs but has not been checked on held-out runs, or one that is reliable but saves less than the target.
