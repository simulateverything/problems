---
id: gpu-spiking-network-simulator-million-neurons
title: Spiking networks of one million neurons on one GPU
short: A simulator that runs networks of a million spiking neurons on one graphics card and matches the activity of an established simulator.
field: neuroscience
tags:
- spiking network
- gpu
- simulator
- neural network model
- brain simulation
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Modellers could test circuit hypotheses at cortical-column scale on one workstation instead of waiting in a cluster queue.
target:
- metric: Mean firing rate error against NEST on the same networks, benchmark networks of 10⁵ to 10⁶ neurons
  goal: ≤ 5% relative error
- metric: Spike time agreement with NEST for a deterministic test network with fixed inputs, fraction of spikes within 0.1 ms
  goal: ≥ 99% of spikes
- metric: Wall time for 10 s of simulated activity, 10⁶ neurons with 1,000 synapses each, one H100 GPU
  goal: ≤ 60 s
- metric: GPU memory used per synapse, including connectivity and state, on one H100 GPU
  goal: ≤ 12 bytes
compute: A few GPU-months of development. Each benchmark run takes minutes on one H100, and the NEST reference runs take hours on a CPU node.
starting_points:
- name: NEST
  url: https://github.com/nest/nest-simulator
  note: A well-tested simulator for large spiking networks, and the reference for activity statistics.
- name: GeNN
  url: https://github.com/genn-team/genn
  note: An open GPU code generator for spiking networks, a useful comparison for single-GPU design.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A spiking network models each neuron as a unit that fires discrete electrical pulses, called spikes, which travel along synapses to other units. Cortex-scale networks contain millions of neurons and billions of synapses, so the limits are memory and the cost of delivering spikes to the right targets at the right time.

Established CPU simulators such as NEST handle large networks well, but the largest runs need a cluster. GPU simulators can run on one card, but they do not always reproduce the activity of the reference simulator, and their results can differ in subtle ways.

The problem is to build a GPU simulator that runs networks of about a million neurons on one card, with activity that matches NEST on the same networks, and with spike delivery that does not slow down when firing rates rise.

## Why it matters

Computational neuroscientists use these simulators most days to test whether a proposed circuit produces realistic activity. A researcher with a cortical model would run a parameter sweep on one GPU overnight rather than wait for a cluster queue.

## The benchmark

Status: **needed**.

Reference runs use NEST on the same network files, with identical connectivity and delays, for published benchmark models such as the balanced random network of Brunel (2000). The held-out part is test networks whose parameters, such as firing rate and synaptic strength, are chosen by the benchmark keepers after the code is frozen. The harness compares firing rates, spike interval statistics and spike times on deterministic tests, and reports memory and wall time on one H100.

## What exists today

NEST and Arbor run large networks on CPU clusters with well-tested statistics. GeNN and other GPU simulators run networks on one card, sometimes faster than CPU runs, but with different numerical choices and narrower model support. On one GPU, a million neurons with realistic synapse counts is close to the memory limit, and open GPU tools vary in how closely they match the reference.

## Where to start

Use the balanced network of Brunel (2000) as the first test, and match NEST rates before adding features. Store connectivity in a compressed sparse format on the GPU, and deliver spikes through a per-timestep buffer sorted by delay. Profile the time spent on spike delivery and memory access before tuning anything else. Keep the random number generator and time step identical to NEST for the deterministic tests. Add plasticity only after static networks pass.

## What counts

Meets the target if the rate and spike time lines pass on the hidden test networks and the speed and memory lines are met on one H100. Partial results earn credit for matching NEST on static networks, or for meeting the speed line at a smaller network size.
