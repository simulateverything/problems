---
id: gpu-dglap-evolution-kernels
title: GPU kernels for fast DGLAP evolution of parton distributions
short: Fast code that evolves parton distributions from one energy scale to another, which fits and predictions call millions of times.
field: particle
tags:
- dglap-evolution
- gpu
- parton-distributions
- numerical-methods
- perturbative-qcd
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: PDF fits and LHC predictions could run many more replicas and scale variations in the same time, with evolution no longer the bottleneck.
target:
- metric: Evolved parton distributions at a grid of 10⁴ points, relative difference against a reference evolution code at NNLO
  goal: ≤ 10⁻⁴
- metric: Time to evolve one PDF set to 100 scales, one H100 GPU
  goal: ≤ 1 s
- metric: Time to evolve one PDF set to 100 scales, one 64-core CPU node
  goal: ≤ 60 s
compute: Evolution is a modest cost per set. The work is mostly in validation and in the number of sets to be evolved.
starting_points:
- name: LHAPDF
  url: https://lhapdf.hepforge.org
  note: Standard library for evaluating PDF sets, useful for checking results.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The distributions of quarks and gluons in a proton change with the energy scale at which they are probed. This change is described by the DGLAP equations, which are integro-differential equations in momentum fraction and scale. They are solved numerically, on a grid of momentum fractions, by repeatedly applying kernels that are computed to a fixed order in the strong coupling.

A PDF fit or a cross section prediction may need the evolution for thousands of replicas, many scales and several perturbative orders. Each evolution is quick on a CPU, but the total cost adds up, and public codes differ in their numerical schemes and speed.

The ask is a GPU implementation of NNLO evolution that matches a reference evolution code to a tight tolerance, and that is fast enough that evolution is no longer the bottleneck for a large fit.

## Why it matters

Every PDF-based prediction at a collider needs evolved distributions. Faster evolution means that fits, uncertainty studies and scale variations can be run for more replicas and more orders at the same cost.

## The benchmark

Status: **needed**.

The reference is an established evolution code run at NNLO on a set of public PDF sets, with the same strong coupling and quark masses. The held-out part uses PDF sets from a recent fit released after the code is frozen. The harness compares evolved distributions on a grid, and measures the time per set on one H100 GPU and one 64-core CPU node.

## What exists today

Several CPU evolution codes are in common use, and they are accurate and well tested. LHAPDF evaluates the results quickly, but evolution itself is usually done inside fitting and prediction codes. GPU implementations exist in research prototypes, but no widely used public GPU evolution code is standard. The gap is in speed on GPUs and in a tested interface to fitting tools.

## Where to start

Write the NNLO evolution on a single CPU core first, and compare with a reference code on a set of public PDFs. Then port the matrix operations to the GPU and check the tolerance at each scale. Batch many PDF replicas together, and measure the time per set as the batch size grows.

## What counts

The code meets the target when its evolved distributions match the reference within the stated tolerance and the timing is reached. Partial credit goes to a correct CPU implementation, and to a GPU version that is accurate at LO or NLO.
