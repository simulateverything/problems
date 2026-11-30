---
id: gpu-solver-for-detailed-neurons
title: A GPU solver for detailed single-neuron models
short: A fast, faithful way to run detailed models of single nerve cells on graphics cards, so large brain simulations are no longer held back one cell at a time.
field: neuroscience
tags:
- neuron model
- gpu
- cable equation
- compartmental model
- numerical solver
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Labs could run thousands of detailed neuron models in parallel on one workstation, which makes large circuit studies affordable.
target:
- metric: Voltage trace error against NEURON, the reference solver, worst case over the benchmark morphologies and current protocols, same channel models
  goal: ≤ 0.1 mV
- metric: Spike time error against NEURON on the same benchmark cells and protocols, mean absolute error
  goal: ≤ 0.05 ms
- metric: Wall time for 1,000 neurons of the benchmark set, 100 ms of simulated time each, one H100 GPU
  goal: ≤ 30 s
- metric: Throughput against CoreNEURON running the same models on one 64-core CPU node
  goal: ≥ 10× CoreNEURON
compute: A few GPU-weeks of development and testing. Each benchmark run takes minutes on one H100, and the reference runs take CPU hours.
starting_points:
- name: NEURON
  url: https://github.com/neuronsimulator/nrn
  note: The widely used simulator for detailed neuron models; its numerical results are the reference here.
- name: CoreNEURON
  url: https://github.com/BlueBrain/CoreNeuron
  note: A NEURON-compatible backend that already runs parts of the work on GPUs, and a useful speed comparison.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A real neuron is a branching tree. Its dendrites and axon are split into many small pieces, each with its own voltage, and the voltage in one piece affects its neighbours. Modellers describe this with a cable equation, and solve it numerically on a grid of compartments. Each compartment also carries ion channels with their own kinetics, which makes the calculation slow.

The problem is to write a solver that runs such models on a graphics card and gives the same answers as the trusted CPU solver, within a small and stated error. Most of the time goes into a tree-shaped linear system at every time step, so the work has to be arranged so that many cells and many branches run at once.

A working tool would let a lab simulate many detailed cells at once on one machine, instead of choosing a few cells because each one costs so much to run.

## Why it matters

Neuroscientists who build detailed models of cortex or of insect circuits need to run many cells together. A lab studying how dendrites process input would use the solver on day one to test hundreds of morphology and channel variants overnight.

## The benchmark

Status: **needed**.

Reference traces come from NEURON, run in double precision on a fixed set of published morphologies and channel models taken from public model databases. The benchmark uses held-out current and synaptic stimulus protocols, such as steps, ramps and short pulses, which the developer does not see until the code is frozen. The harness reports voltage error per compartment, spike time error and wall time on one H100 GPU.

## What exists today

NEURON and Arbor run detailed models accurately on CPUs, and CoreNEURON adds GPU support for part of the work. GPU coverage of channel types is partial in the open tools, and large sets of cells are still limited by CPU time. The accurate solvers are well tested; the gap is speed on a single GPU across the full range of standard models.

## Where to start

Begin by reproducing one NEURON reference run in the test harness. Then port the tree solver, which is the standard Hines algorithm, to CUDA, grouping cells with the same morphology so that threads stay busy. Test each channel model separately against fixed-step reference runs before combining them. Cells with identical trees can share one kernel launch. Add adaptive time steps only after the fixed-step version matches the reference.

## What counts

Meets the target if all accuracy lines pass and the speed lines are met on one H100. Partial results earn credit for matching the reference on a subset of channel types, and for a speed-up on one morphology class that stays within the error lines.
