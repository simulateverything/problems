---
id: electron-phonon-relaxation-simulator
title: A simulator for electron-phonon relaxation after a pulse
short: A tool that follows how hot electrons pass their energy to the crystal lattice after a light pulse.
field: quantum-matter
tags:
- electron-phonon
- relaxation
- ultrafast
- nonequilibrium
- two-temperature
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Materials groups could predict how long a metal stays hot after a pulse, and design films for fast detectors or switches.
target:
- metric: Electron and phonon temperatures vs time, model metal with Eliashberg coupling, vs a converged reference, max error
  goal: ≤ 3 % over the full relaxation
- metric: Wall time for one relaxation run to 10 ps, one H100 GPU
  goal: ≤ 10 min
- metric: Accuracy for a second, fresh material model, with its coupling set by the reference, relative error in relaxation time
  goal: ≤ 5 %
compute: Time stepping of coupled electron and phonon distributions over a momentum grid, with a coupling integral that must be recomputed at each step. A single GPU is enough for one run.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Open code for electronic structure and electron-phonon coupling, the usual source of the input for these models.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

After a pulse, electrons in a metal can be far hotter than the crystal lattice. Over picoseconds, they pass their energy to phonons, the vibrations of the lattice. The speed of this step decides how fast the material recovers, which matters for switching and detection devices.

The standard picture uses two temperatures, one for electrons and one for phonons, but it is too crude for many metals. Electron distributions can be far from thermal, and the coupling depends on the energy and momentum of each electron. Full Boltzmann-type calculations capture this, but they cost a lot.

The task is a simulator that follows the electron and phonon distributions through relaxation, using the material's own electron-phonon coupling. It should agree with a converged reference over the whole relaxation, not only at the end.

## Why it matters

Engineers and physicists who design ultrafast switches and detectors need to know how quickly a film returns to equilibrium. A fast, accurate simulator lets them compare candidate metals and film thicknesses before any device is made.

## The benchmark

Status: **needed**.

Reference data come from converged Boltzmann-type runs for the same electron-phonon coupling, on a fixed momentum grid. The benchmark uses materials and pulse settings fixed after the code is frozen, and a second material model held back for the final check. The harness compares the electron and phonon temperatures over time, and reports the relaxation time and the wall time for one run.

## What exists today

Two-temperature models are cheap and widely used, but they miss non-thermal electron distributions and are often off by large factors for some metals. Full Boltzmann-type codes are accurate but slow for many runs. Some groups combine them with first-principles coupling, but that work is often tied to one material.

## Where to start

- Begin with the two-temperature model, and check it against a converged Boltzmann reference for a simple metal.
- Add the momentum and energy dependence of the coupling, and see where the two-temperature model fails.
- Write a reduced Boltzmann solver on a fixed grid, and optimise the coupling integral on a GPU.
- Test the coupling on a second material, with the coupling taken from a reference calculation.

## What counts

Meeting the accuracy target over the whole relaxation, with the speed target, earns full credit. A reduced solver that matches the reference on one metal earns partial credit.
