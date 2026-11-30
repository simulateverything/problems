---
id: optimal-experiment-design-parameter-estimation
title: Choosing the most informative next experiment for a device
short: A planner that picks each next measurement so that device parameters are pinned down with the fewest runs.
field: quantum-tech
tags:
- experiment-design
- bayesian-inference
- fisher-information
- characterization
- active-learning
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: A calibration run could stop once it has enough information, rather than following a fixed list of scans.
target:
- metric: Mean relative error of 12 device parameters after a fixed experiment budget, simulated devices, vs random experiment choice
  goal: ≤ 50 % of random-design error
- metric: Planning time per decision, one laptop CPU
  goal: ≤ 1 s
- metric: Final parameter error vs the Fisher-information lower bound, 200 simulated devices
  goal: within 1.5× of the bound
compute: Planning runs on a laptop. Building the 200 simulated devices and their reference bounds needs a few CPU hours.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Calibrating a device means choosing which experiments to run. Each measurement costs time, and some measurements tell you much more than others. A standard list of scans is easy to follow but not always wise. Once the device is roughly known, a scan at a particular setting can separate two candidate values that a fixed list would never test.

The method has to plan under uncertainty. The best next experiment depends on what the data has taught so far, and the planner must weigh several parameters that interact. Greedy choices can waste runs, while exhaustive planning is far too slow for a live device.

The task is a planner that picks each next experiment to reduce the uncertainty of the device parameters as much as possible for a fixed budget. It should be fast enough to run between shots and report when further runs will not help.

## Why it matters

Groups that calibrate large numbers of qubits or spin devices have limited machine time each week. A planner that finds the informative measurements first lets them finish a full characterization sooner and spend the rest of the week on experiments.

## The benchmark

Status: **needed**.

The test set has 200 simulated devices with 12 uncertain parameters, drawn from a seed the benchmark keepers hold back until the code is frozen. Each device is measured under a fixed budget of experiments, using the planner and a random-choice baseline. The harness reports the final error for each parameter and compares it with the Fisher-information bound computed from the true device. Planning time is measured on one laptop CPU.

## What exists today

Optimal experiment design is a mature field in statistics, and Bayesian and information-based design methods are used in some quantum characterization work. Published results show gains over fixed scan lists for a few parameters. Many methods are slow when the parameter count grows, and most are tested on single-device case studies. A shared benchmark that compares planners across many simulated devices is not common.

## Where to start

Set up a simulated device with 12 parameters and a set of candidate experiments. Compute the Fisher information for each candidate at the current estimate, and pick the one with the largest expected reduction in uncertainty. Use a particle or grid approximation of the posterior when the estimate is far from the truth. Measure planning time per decision. Compare the final errors with random choice and with the Fisher bound.

## What counts

The problem is met if the mean parameter error is at most half of the random-design error, the planner takes at most one second per decision, and final errors are within 1.5× of the bound. Partial credit goes to planners that beat random choice on a subset of parameters, or that meet the time limit with a weaker bound.
