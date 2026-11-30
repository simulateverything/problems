---
id: poisson-negf-self-consistent-nanowire
title: Robust Poisson-NEGF solver for gate-all-around nanowires
short: A solver that reliably couples the electric field of the gate with quantum electron transport in a very thin nanowire transistor.
field: electronics
tags:
- poisson
- negf
- self-consistent
- nanowire
- convergence
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Nanowire transistor studies could be run across a full gate-voltage range without manual rescue of the convergence loop.
target:
- metric: Fraction of 50 test gate-voltage and geometry combinations that converge to the same charge profile as a reference fixed-point solver (relative charge error ≤ 1 %)
  goal: ≥ 98 %
- metric: Charge density and potential at the channel, versus a reference solution on 10 test nanowires (maximum relative error)
  goal: ≤ 1 %
- metric: Wall time for a full transfer curve of 30 gate voltages on one 32-core CPU node, 5 nm diameter nanowire
  goal: ≤ 2 h
compute: A transfer curve needs about 30 self-consistent solutions, each with dozens of iterations of the transport solver. A few CPU hours per device on one node.
starting_points:
- name: Kwant
  url: https://github.com/kwant-project/kwant
  note: A quantum transport framework whose transport step could be coupled to a Poisson solver.
- name: DEVSIM
  url: https://github.com/devsim/devsim
  note: An open device simulator with a Poisson solver that can serve as a reference for the electrostatics.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a gate-all-around nanowire, the gate surrounds the channel. The electron density sets the electric field, and the field sets the electron density. This loop must be solved self-consistently. In thin wires, the loop can oscillate or converge to a wrong state, and users often adjust mixing parameters by hand until the answer looks right.

This problem asks for a robust solver that couples a Poisson equation for the electrostatics with a quantum transport calculation. It should converge across the full gate range, detect cases where it reaches a false solution, and return the same charge profile as a reference fixed-point solver when it converges. It should run efficiently over a full transfer curve.

The coupling is standard. The difficulty is in the nonlinear feedback at low density and near threshold, where small changes in potential cause large changes in charge.

## Why it matters

Nanowire transistor designers use the self-consistent charge and potential to set gate control and threshold voltage. A reliable solver lets them run large design sweeps without manual tuning.

## The benchmark

Status: **needed**.

Reference solutions come from a fixed-point solver with fine mixing, run on 50 combinations of gate voltage and nanowire geometry on one 32-core CPU node. The test set includes 20 combinations generated after the code is frozen, at gate voltages near threshold.

The harness reports the fraction of combinations converged to the reference charge profile, the maximum relative error in charge and potential, and the wall time for a 30-point transfer curve.

## What exists today

Poisson-NEGF coupling is standard in quantum transport research, and most published codes use simple mixing schemes. Convergence can be slow or fail near threshold, and a user often needs to tune parameters for each device. Robust, open, general-purpose solvers with a convergence report are uncommon.

## Where to start

Begin with a simple one-dimensional case with a known solution, then move to a cylindrical nanowire. Test a few mixing schemes, and add an automatic step-size control when the residual grows. Check each converged solution against a fine fixed-point reference, and flag any that differ. Finally, use the previous gate voltage as the initial guess along the transfer curve to reduce cost.

## What counts

A solver that meets the convergence, accuracy and runtime lines earns full credit. Partial credit goes to a robust solver for one geometry, to a reliable near-threshold convergence, and to an automatic check that catches false solutions.
