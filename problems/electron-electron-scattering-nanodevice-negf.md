---
id: electron-electron-scattering-nanodevice-negf
title: Electron-electron scattering in nanoscale transistor transport
short: A method that includes electron-electron collisions in a quantum calculation of current through a very small transistor channel.
field: electronics
tags:
- electron-electron
- scattering
- negf
- many-body
- quantum-transport
difficulty: 90
benchmark: needed
status: open
reviewed: false
unlocks: Designers could tell when electron collisions matter for a nanoscale channel, instead of assuming they are negligible.
target:
- metric: Current with electron-electron scattering versus an exact solution on 3 one-dimensional test channels with few electrons (relative error)
  goal: ≤ 5 %
- metric: Current versus a reference many-body calculation on 5 held-out short channels with 50 atoms (mean relative error)
  goal: ≤ 10 %
- metric: Wall time for one bias point of a 3 nm channel with 2000 orbitals, one H100 GPU
  goal: ≤ 24 h
- metric: 'Pass/fail: the method conserves particle number and energy to a stated tolerance over the full run'
  goal: Pass
compute: Many GPU days for a single bias point of a realistic channel. Small test systems need only CPU time.
starting_points:
- name: Kwant
  url: https://github.com/kwant-project/kwant
  note: A quantum transport framework for building the non-interacting reference.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Standard quantum transport treats each electron as moving in an average field created by the others. In a very short channel, electrons may collide with each other, and these collisions can change the current and the heat produced. The exact treatment is expensive, and most transistor models ignore the effect. Whether it matters for a real channel is an open question.

This problem asks for a method that adds electron-electron scattering to a NEGF calculation, at a level beyond the mean field. It should include the collisions in a controlled way, conserve particle number and energy, and reproduce exact results on small test systems. It should also be affordable enough to run a bias point of a realistic nanoscale channel.

The physics is well known in the abstract, with many-body self-energies such as the GW approximation as the usual tools. The difficulty is that these approximations are costly, can break conservation laws, and have not been tested at device scale.

## Why it matters

Researchers who study ultrashort channels need to know whether electron collisions change the current or the heat. An open method would show when the usual mean-field model is safe and when it is not.

## The benchmark

Status: **needed**.

Reference currents come from exact diagonalisation for 3 one-dimensional channels with few electrons, and from a reference many-body calculation on 5 short channels with 50 atoms, both run on a 64-core CPU node. The held-out set consists of channels generated after the method is frozen, with new interaction ranges.

The harness reports the relative error against exact results, the error against the many-body reference, the conservation of particle number and energy over the run, and the wall time for one bias point on one H100 GPU.

## What exists today

GW and related approximations have been used for electron-electron scattering in small molecules and bulk materials. For transport through nanoscale channels, published studies cover small systems and simple models. Conservation laws are often broken by approximations, and device-scale calculations are rare. No open code is tuned for transistor-scale channels.

## Where to start

Begin with a one-dimensional channel with a few electrons, where exact diagonalisation gives the answer. Add a simple self-energy, and check conservation of particle number and energy. Then move to a second-order approximation, compare with the exact result, and measure the error as interaction strength grows. Only after this, scale up the channel length on the GPU, and test whether the method remains stable.

## What counts

A method that meets the accuracy, conservation and runtime lines earns full credit. Partial credit goes to a conserving method that is accurate for one-dimensional channels, and to a stable short-channel calculation that matches the many-body reference.
