---
id: time-dependent-negf-transistor-switching
title: Time-dependent quantum transport for transistor switching
short: A simulation of how electrons in a nanoscale transistor respond when the gate voltage is switched on and off quickly.
field: electronics
tags:
- time-dependent
- negf
- switching
- quantum-transport
- dynamics
difficulty: 88
benchmark: needed
status: open
reviewed: false
unlocks: Designers could check whether a nanoscale switch is fast and clean, including the transient currents that static calculations miss.
target:
- metric: Transient drain current after a gate step, versus a reference real-time calculation on 5 test devices (maximum relative error over 1 ps)
  goal: ≤ 3 %
- metric: Steady-state current after the transient, versus the static NEGF result for the same bias (relative error)
  goal: ≤ 0.5 %
- metric: Wall time for 1 ps of simulated switching of a 5 nm channel with 10⁴ orbitals, one H100 GPU
  goal: ≤ 24 h
compute: Many GPU days for a full switching study, because the time steps must be small compared with the electron dynamics. A first version can use a smaller device to keep costs low.
starting_points:
- name: Kwant
  url: https://github.com/kwant-project/kwant
  note: A static transport framework whose results can check the steady-state limit.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Transistors switch on and off in picoseconds, and the current does not settle at once. A static calculation gives the steady current for a fixed gate voltage, but it cannot show the transient. For a nanoscale channel, the transient may include reflections from the contacts and charge that moves in and out of the channel. These effects can set the speed and noise of a switch.

This problem asks for a time-dependent quantum transport solver that starts from a static NEGF state and follows the response to a gate step. It should evolve the electron states in time, keep the leads correctly coupled, and return the current over time. It should also reproduce the static result once the transient has died away.

The method is known in principle, and reference calculations exist for small systems. The difficulty is cost and stability: the time step must resolve fast electron motion, the leads must absorb outgoing waves, and the calculation must stay accurate over many picoseconds.

## Why it matters

Circuit and device designers use transient currents to decide whether a switch is fast enough, and whether it produces unwanted spikes. A tool that resolves these effects would reveal problems that a steady-state model hides.

## The benchmark

Status: **needed**.

Reference transients come from a real-time calculation on 5 small devices, run on a 64-core CPU node with a high-accuracy time integrator. The test set includes devices generated after the code is frozen, with different gate geometries.

The harness reports the maximum relative error of the transient current over 1 ps, the error in the steady state after the transient, and the wall time for 1 ps of switching on one H100 GPU.

## What exists today

Time-dependent quantum transport methods exist for small molecular and nanowire systems, and some are implemented in research codes. They are much slower than static NEGF, and most published studies use very small devices. Long-time stability with absorbing leads is an open problem, and no open code is tuned for transistor-scale switching.

## Where to start

Begin with a one-dimensional tight-binding chain with a time-dependent gate, and compare with an analytic or exact result for a simple step. Use a wide-band or absorbing lead model first, then move to a full lead description. Check the steady state against the static NEGF code at the end of each run. Use a GPU-friendly time integrator, and profile the cost per time step before scaling to a transistor-size device.

## What counts

A solver that meets the transient accuracy, steady-state and runtime lines earns full credit. Partial credit goes to a correct one-dimensional code, to a stable long-time run with absorbing leads, and to a transistor-size run that matches the static limit.
