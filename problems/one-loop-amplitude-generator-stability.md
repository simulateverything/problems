---
id: one-loop-amplitude-generator-stability
title: Automated one-loop amplitude generator with numerical stability checks
short: A generator that writes fast, stable one-loop amplitude code for a Lagrangian, with checks that flag unreliable phase-space points.
field: particle
tags:
- one-loop-amplitudes
- amplitude-generation
- numerical-stability
- feynman-rules
- code-generation
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: A new model could get one-loop amplitudes for its processes in a day, with the stability of published codes, instead of months of hand work.
target:
- metric: Agreement of one-loop amplitudes with a reference code for 2 → 4 processes at 100 random phase-space points, relative difference
  goal: ≤ 10⁻⁶
- metric: Fraction of phase-space points needing higher precision, for a standard QCD process at one 64-core CPU node
  goal: ≤ 1%
- metric: Time to generate and compile the code for a process with 1000 diagrams, one 64-core CPU node
  goal: ≤ 30 min
compute: Generation and compilation are the main cost. Evaluation of the code is cheap.
starting_points:
- name: FeynRules
  url: https://feynrules.irmp.ucl.ac.be
  note: Tool that turns a Lagrangian into Feynman rules for amplitude codes.
- name: OpenLoops
  url: https://openloops.hepforge.org
  note: Established one-loop amplitude generator to benchmark against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A one-loop amplitude is a sum over diagrams with a closed loop of virtual particles. For a process with several particles, the number of diagrams grows quickly, and the loop integrals are numerically unstable at some phase-space points. Turning a new Lagrangian into a working amplitude code is therefore a large task, and it has to be redone for each model.

Modern generators build the Feynman rules automatically, reduce the loop integrals and then write optimized code. Stability is the hard part: at some kinematics, cancellations between terms lose many digits, and the code must detect those points and recompute them with higher precision.

The ask is a generator that takes a Lagrangian and a process, produces a one-loop code, and flags unstable points in a way that keeps the error below the stated tolerance on a held-out set of kinematics.

## Why it matters

Theorists building beyond-Standard-Model predictions and experimentalists preparing precision measurements need one-loop amplitudes for many processes and models. Automated generation with a stability check makes these predictions faster to produce and easier to trust.

## The benchmark

Status: **needed**.

The reference is an established one-loop generator run on the same processes and models. The held-out part is a new set of processes and phase-space points chosen after the generator is frozen, including points near collinear and soft limits. The harness compares amplitudes at random points, counts how many points need higher precision, and times generation and compilation on a 64-core CPU node.

## What exists today

OpenLoops, GoSam and MadLoop generate one-loop amplitudes automatically for Standard Model processes and several models, and they are used in production. Their stability handling is good for common processes. Support for new models and for very large diagram sets varies, and the time from a new Lagrangian to a tested code can still be long.

## Where to start

Take a simple Lagrangian with two new particles, and generate the one-loop amplitude for a 2 → 2 process. Compare with a reference code at random points, and check the stability flags. Then extend to 2 → 4 processes and to a model with more fields. Measure the fraction of points that need higher precision for each process.

## What counts

The generator meets the target when its amplitudes agree with the reference at the stated level on the held-out processes, with the stated fraction of unstable points and timing. Partial credit goes to correct amplitudes for one model at 2 → 2, and to a stability flag that catches a known set of unstable points.
