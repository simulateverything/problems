---
id: tree-level-helicity-amplitude-recursion
title: Fast tree-level helicity amplitudes for many-gluon processes
short: A recursion code that computes tree-level gluon and quark amplitudes for processes with many final-state particles, in microseconds per point.
field: particle
tags:
- helicity-amplitudes
- tree-level
- recursion
- gluon-scattering
- event-generation
difficulty: 12
benchmark: needed
status: open
reviewed: false
unlocks: Matrix elements for high-multiplicity final states would be cheap enough to run inside every event generation step.
target:
- metric: Agreement of squared amplitudes with a reference code for 10⁶ random phase-space points, relative difference
  goal: ≤ 10⁻¹²
- metric: Time per phase-space point for a process with 8 final-state gluons, one 64-core CPU node, single thread
  goal: ≤ 10 μs
- metric: Fraction of points where the numerical result is unstable compared with a quadruple-precision reference
  goal: ≤ 10⁻⁶
compute: Evaluation is very cheap. The main work is in validation over many points and processes.
starting_points:
- name: OpenLoops
  url: https://openloops.hepforge.org
  note: Established amplitude code with tree-level pieces to benchmark against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Tree-level amplitudes are the lowest-order contributions to scattering processes. For gluons and quarks, the number of Feynman diagrams grows very fast with the number of particles, but the Berends-Giele and related recursion relations let the amplitudes be built from smaller ones. Helicity amplitudes, which fix the spins of the external particles, are especially efficient in this approach.

Tree-level codes are well understood, but speed and numerical stability still matter, because an event generator evaluates them billions of times. The difficulties are in the bookkeeping, in the handling of degenerate kinematics and in making the code fast on modern CPUs.

The ask is a tree-level code for many-gluon and quark processes that matches a reference code at high precision, runs at the stated speed on one core, and stays stable at points where the amplitude is small.

## Why it matters

Event generators call tree-level matrix elements at every step of a simulation. Faster matrix elements cut the cost of simulating high-multiplicity final states at the Large Hadron Collider.

## The benchmark

Status: **needed**.

The reference is an established tree-level generator and a quadruple-precision evaluation of the same amplitudes. The held-out part is a set of processes with more final-state particles than those used in development, chosen after the code is frozen. The harness compares squared amplitudes at random phase-space points, checks stability against the quadruple-precision values, and times evaluation on one core of a 64-core CPU node.

## What exists today

Tree-level recursion codes are widely used, and several generators include optimized tree-level pieces. Speed for many-gluon processes is good, and the state of the art is well documented in the literature. A small, open code with a fully documented benchmark and stability tests is still useful for teaching and for comparisons.

## Where to start

Implement the Berends-Giele recursion for four-gluon and five-gluon amplitudes, and compare with known analytic results. Extend to quark lines, then to eight final-state gluons. Measure the time per point, and check stability at soft and collinear points. Use quadruple precision as the reference for the stability test.

## What counts

The code meets the target when it matches the reference at the stated precision on the held-out processes, with the stated speed and stability. Partial credit goes to correct four-gluon and five-gluon amplitudes, and to a documented stability test at soft and collinear points.
