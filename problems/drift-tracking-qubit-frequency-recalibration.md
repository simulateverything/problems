---
id: drift-tracking-qubit-frequency-recalibration
title: Tracking drifting qubit frequencies between calibrations
short: An online method that keeps qubit settings accurate as they wander, using only the measurements already being taken.
field: quantum-tech
tags:
- calibration
- drift
- qubits
- online-estimation
- control
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: A device could stay tuned for days between full recalibrations, so far less machine time goes to routine tune-up.
target:
- metric: Mean absolute error between tracked and true qubit frequency over a 24-hour simulated drift with 1/f noise, 10 qubits
  goal: ≤ 20 kHz
- metric: Extra calibration measurements per day, compared with a fixed-schedule recalibration on the same simulated drift
  goal: ≤ 25 % of baseline
- metric: Latency per update, one laptop CPU
  goal: ≤ 100 ms
compute: Simulating a day of drift for ten qubits takes minutes on a laptop CPU. No GPU is required.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A superconducting or spin qubit does not keep one frequency. Small changes in temperature, charge and nearby material shift it over minutes and hours. A device that was tuned in the morning can be off target by the afternoon. The usual fix is to repeat a full calibration on a fixed schedule, which takes machine time and often happens more often than needed.

The problem is that the best time to recalibrate depends on how fast each qubit is drifting, and that changes too. A tracker must work from the measurements that already run for other reasons. Its estimates are noisy, and a bad update can make a good qubit worse.

The task is to build an online tracker that updates each qubit's frequency and tells the operator when a full recalibration is actually needed. It should use few extra measurements and stay stable when the drift model is wrong.

## Why it matters

Quantum computing and sensing groups that run long experiments need their qubits at the right frequency for hours. A tracker lets a group decide, each morning, whether the device needs a full tune-up or only a small correction. That keeps the machine running more of the day.

## The benchmark

Status: **needed**.

The benchmark uses simulated 24-hour drift for ten qubits, with a 1/f noise model and occasional jumps. The drift histories form a hidden set, generated from random seeds that the benchmark keepers hold back until the code is frozen. Each tracker's estimate is compared with the true frequency at every time step. The harness also counts the extra measurements each strategy uses. Timing is measured on one laptop CPU.

## What exists today

Most labs use fixed-schedule recalibration, often scripted by hand. Some control stacks include simple feedback that nudges a frequency using a single Ramsey measurement each hour. These methods work when drift is slow and steady. They lag behind sudden jumps and do not decide when to recalibrate. Few published trackers are tested on a shared simulated drift benchmark.

## Where to start

Write a simulator of 1/f frequency noise and occasional jumps first. Use a Kalman-style filter with a drift model whose parameters are learned online. Feed it the Ramsey results already taken during routine operation. Add a rule that triggers full recalibration when the filter's uncertainty grows past a set limit. Compare its extra measurements per day against a fixed schedule on the same drift histories.

## What counts

The problem is met if the mean frequency error stays at or below 20 kHz over 24 hours and the method uses at most a quarter of the extra measurements of the fixed schedule. Partial credit goes to trackers that meet the accuracy line on drift without jumps, or that detect jumps within a set number of updates.
