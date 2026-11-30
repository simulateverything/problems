---
id: autonomous-device-tune-up-agent
title: Autonomous tune-up of a simulated multi-qubit device
short: A control agent that brings a simulated chip from a rough starting point to a fully tuned state with no human steps.
field: quantum-tech
tags:
- autonomous-calibration
- device-tuning
- optimization
- control-agent
- qubits
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: A chip could be brought back to working order overnight, without an expert in the loop, and the time saved could go into experiments.
target:
- metric: Fraction of 500 hidden simulated devices tuned to the target two-qubit gate fidelity
  goal: ≥ 95 %
- metric: Final two-qubit gate error vs the known optimum for each simulated device
  goal: within 10 % of optimum
- metric: Number of device measurements used per device, vs an expert-scripted tune-up sequence on the same simulator
  goal: ≤ 70 % of baseline
- metric: Agent decision time per step, excluding measurement time, one 64-core CPU node
  goal: ≤ 1 s
compute: The simulated devices run on one GPU node. Each tune-up run needs a few hundred simulated measurements and takes minutes.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Tuning a quantum chip means setting many knobs, such as pulse amplitudes, frequencies and timings, until each gate works. Today this is done by an expert who follows a sequence of scripts, checks the results and makes judgment calls when something looks wrong. The sequence works for a known device but breaks when the chip drifts or a qubit behaves differently.

An autonomous agent must choose which measurement to run, read the result, and decide the next step. It must recover from failed fits and skip qubits that are broken. The space of settings is large, and each measurement takes time on a real device. The agent must also know when it has finished.

The task is to build a control agent that tunes a simulated multi-qubit device from a rough start to a set of working two-qubit gates, using a small number of measurements and no human steps.

## Why it matters

Hardware teams that run several devices need to bring each back to working order after maintenance or a power cut. An agent that does this overnight lets an engineer start the day with tuned devices and a short list of problems to check.

## The benchmark

Status: **needed**.

The benchmark uses 500 simulated devices with random imperfections, form a hidden set, generated from a seed the benchmark keepers hold back until the code is frozen. The simulator reports measurement results with realistic noise, and the true optimum for each device is computed by a slower reference optimizer. The harness counts the devices that reach the target fidelity, the final gate error and the measurements used. Decision time is measured on one 64-core CPU node.

## What exists today

Some laboratories have automated tune-up software for specific devices. Academic work on autonomous calibration uses Bayesian optimization and reinforcement learning on small simulated chips. These methods often need a human to set up each new device. Results across many simulated devices are rarely shared, and reliable recovery from failed measurements is still hard.

## Where to start

Write a simulator of a two-qubit device with random imperfections and realistic readout noise. Build a tune-up pipeline from standard steps: frequency, amplitude, then timing. Add a fallback that retries a step with a new starting point when the fit fails. Use Bayesian optimization for the final gate tuning. Measure how many device runs each step uses, and compare with a scripted expert sequence on the same devices.

## What counts

The problem is met if at least 95 % of the 500 devices reach the target fidelity, within 10 % of the optimum, using at most 70 % of the baseline's measurements. Partial credit goes to agents that tune most devices but use more measurements, or that handle single-qubit faults correctly without finishing the two-qubit gates.
