---
id: gpu-pentagon-hexagon-integrals
title: GPU evaluation of one-loop pentagon and hexagon integrals
short: A GPU version of the one-loop scalar integrals with five or six external legs that collider amplitude codes evaluate most often.
field: particle
tags:
- one-loop-integrals
- gpu
- passarino-veltman
- amplitudes
- numerical-precision
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Amplitude codes running on GPUs could compute high-multiplicity one-loop processes at the rate that event generators need.
target:
- metric: Relative accuracy of pentagon and hexagon scalar integrals against a high-precision CPU reference, at 100 random kinematic points
  goal: ≤ 10⁻⁸
- metric: Throughput for batches of 10⁶ kinematic points, one H100 GPU, against a CPU reference on one 64-core node
  goal: ≥ 20× the CPU reference
- metric: Fraction of points needing a higher-precision fallback, for standard QCD kinematics
  goal: ≤ 0.1%
compute: Evaluation is fast per point. The work is in validation at many points and in the GPU batching.
starting_points:
- name: OpenLoops
  url: https://openloops.hepforge.org
  note: Established one-loop amplitude code, which uses scalar integrals of this kind.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Scalar one-loop integrals with five or six external legs are needed in almost every one-loop amplitude with many particles. They can be reduced to simpler integrals in several ways, and the reduction is numerically unstable near some kinematic configurations, where Gram determinants vanish. Codes handle this with a mix of methods and fall-back precisions.

The evaluation is repeated across a huge number of phase-space points in an event generator, so throughput matters as much as the accuracy at each point. CPU codes are well tuned, but GPUs are used less, and the batching and the fall-back logic are hard to run efficiently in parallel.

The ask is a GPU code for pentagon and hexagon scalar integrals that matches a high-precision CPU reference, runs at the stated throughput on a batch of points, and falls back in a small fraction of cases.

## Why it matters

Event generators and amplitude codes call these integrals at every phase-space point. Faster integrals on GPUs make it possible to run high-multiplicity predictions on the same hardware as the rest of the simulation.

## The benchmark

Status: **needed**.

The reference is a high-precision CPU evaluation of the same integrals, using an established library. The held-out part is a set of kinematic points for standard QCD processes, drawn with a seed chosen after the code is frozen, and including points close to vanishing Gram determinants. The harness compares accuracy and fall-back rate, and times batches of 10⁶ points on one H100 GPU and one 64-core CPU node.

## What exists today

Public libraries evaluate one-loop scalar integrals on CPUs with stable methods and fall-back precision, and they are used in production amplitude codes. GPU versions exist in research prototypes for some integrals, but few cover the full set with fall-back logic in a tested public package.

## Where to start

Implement the pentagon scalar integral in double precision on the GPU, and compare with a CPU reference at random points. Add the hexagon case, and then the fall-back at points with small Gram determinants. Measure the fall-back rate and throughput on batches of increasing size. Check the results at the points where the reference itself is least certain.

## What counts

The code meets the target when the accuracy, throughput and fall-back rate meet the stated limits on the held-out points. Partial credit goes to a correct pentagon integral on the GPU, and to a fall-back scheme that keeps the error below the limit on standard kinematics.
