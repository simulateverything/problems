---
id: phonon-scattering-in-negf-devices
title: Electron-phonon scattering inside NEGF device simulations
short: A method that adds the effect of atomic vibrations to the calculation of current through a transistor channel.
field: electronics
tags:
- negf
- electron-phonon
- scattering
- quantum-transport
- self-energy
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Designers could predict how much heat and scattering reduce the current in a nanoscale channel, rather than assuming an ideal transistor.
target:
- metric: Mobility-limited current versus a reference Boltzmann-transport result on 20 test channels, at equal scattering strength (mean relative error)
  goal: ≤ 15 %
- metric: Current change from phonon scattering versus a full-scale reference solution on 5 held-out devices (sign and magnitude)
  goal: Correct sign and within 20 %
- metric: Wall time for one bias point of a 10 nm channel with 10⁵ atoms, one H100 GPU
  goal: ≤ 1 h
compute: Expected to need many GPU hours per device, since the scattering terms are added to every energy point. A first version can use a simplified phonon model to reduce cost.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Provides phonon frequencies and electron-phonon matrix elements for the input model.
- name: Kwant
  url: https://github.com/kwant-project/kwant
  note: A transport framework on which a phonon self-energy could be prototyped.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Electrons in a transistor channel do not move through a perfect crystal. They bump into atomic vibrations, which are called phonons. These collisions reduce the current and turn energy into heat. Most transport codes ignore them, or add them only through a crude mobility model. The NEGF method can include them in principle, by adding a self-energy term that describes the scattering at each energy.

This problem asks for an open way to add electron-phonon self-energies to a NEGF device solver. It should take a device model and a phonon description, include scattering in the transport equations, and return a current that changes correctly with scattering strength. It must also remain stable when the scattering is strong.

The approach is known in principle and has been applied to small systems. The difficulty is scale. Each energy point needs the scattering self-energy, which couples many states, and the calculation becomes expensive for realistic devices.

## Why it matters

Device physicists and heat-flow modellers use this to estimate how much current a real channel loses to scattering, and where the heat is produced. That result shapes channel design and thermal limits.

## The benchmark

Status: **needed**.

Reference currents come from a Boltzmann transport calculation at matched scattering strength for 20 channels, and from a full-scale reference run on 5 held-out devices generated after the code is frozen. The reference hardware is one 64-core CPU node for the Boltzmann runs, and the timing target is one H100 GPU.

The harness reports the mean relative error against the Boltzmann results, the sign and magnitude of the scattering-induced current change on held-out devices, and the wall time for one bias point.

## What exists today

Electron-phonon self-energies have been added to NEGF for small molecular and nanowire systems, and to Boltzmann transport for bulk materials. Full-scale device calculations with realistic phonon models are rare in open codes. Current methods are often accurate in the weak-scattering limit, but become unstable or costly as scattering grows, and they usually run on CPU clusters for days.

## Where to start

Begin with a one-dimensional chain, where the self-consistent Born approximation can be solved exactly, and check the code against that result. Then add a simple phonon model with a fixed scattering rate, and compare with a Boltzmann calculation. Use a damping scheme to keep the self-consistent loop stable at strong coupling. Batch energy points on the GPU, and reuse the phonon Green's functions across bias points.

## What counts

A code that meets the accuracy and GPU timing lines earns full credit. Partial credit goes to a correct one-dimensional implementation, to a stable self-consistent loop at strong scattering, and to a device run that matches the reference sign on held-out cases.
