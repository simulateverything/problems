---
id: compressed-network-control-loop-inference
title: Compressed neural network for plasma control within the loop time
short: A small trained model that runs inside a plasma control loop within its time limit, with its accuracy checked against the full model.
field: plasma
tags:
- neural network
- compression
- real-time inference
- plasma control
- latency
difficulty: 24
benchmark: needed
status: open
reviewed: false
unlocks: Learned controllers could run on ordinary control hardware, which makes them practical on real machines.
target:
- metric: Control output error vs the full network, held-out operating points
  goal: Within 2% RMS
- metric: Inference time per control step, one laptop CPU core
  goal: ≤ 50 µs
- metric: Closed-loop position error vs the full network, held-out simulations
  goal: Within 5%
compute: Compression and testing run on a laptop in hours. The full network is the reference and needs no new training.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A plasma controller has a fixed time to decide what to do. If the decision arrives late, the plasma has already moved. Learned controllers can do better than simple rules, but a large network can be too slow for that time limit on ordinary hardware.

Compression methods such as pruning and quantization can shrink a network. The smaller version is faster, but it can lose accuracy in ways that matter for control, especially at the edges of the operating range.

This problem asks for a compressed version of a plasma control network that runs within the loop time on one CPU core. It must match the full network's outputs and closed-loop performance on held-out operating points.

## Why it matters

Control teams want learned controllers that run on the hardware they already have. On day one, a team would compress its network and run it in the control software on a bench test, checking the latency and the outputs.

## The benchmark

Status: **needed**.

Reference data are the outputs of a full control network on a public set of operating points and closed-loop simulations. A held-out set of operating points is chosen with a fixed rule after the compressed model is frozen, and each output is compared with the full network on the same inputs. The test includes points at the edge of the operating range.

The harness reports output error, latency and closed-loop error on one laptop CPU core.

## What exists today

Pruning and quantization are standard for smaller models, and they are used in several fast control settings outside fusion. Few studies test compressed networks for plasma control in closed loop. Honest status: the methods are mature, but their closed-loop effect on plasma control is not well documented.

## Where to start

Take a trained control network and measure its latency on the target CPU. Apply quantization and pruning in steps, and after each step measure the output error and the latency. Stop at the smallest model that meets the output target, then run it in closed loop against the full network on held-out simulations. Report which operating points are most affected.

## What counts

A compressed model that meets the output, latency and closed-loop targets on held-out operating points meets the goal. Partial credit goes to a model that meets the latency target but not the closed-loop target.
