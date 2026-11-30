---
id: electron-phonon-thermal-conductivity-solver
title: Electron and phonon thermal conductivity in one solver
short: A solver that gives the heat conduction of a metal from its electrons and its lattice vibrations, computed together.
field: quantum-matter
tags:
- thermal conductivity
- electron-phonon
- phonons
- metals
- transport
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Thermal design of metal films and devices could use one consistent number for electron and lattice heat flow.
target:
- metric: Total thermal conductivity vs a converged reference, metal with known electron-phonon coupling, relative error
  goal: ≤ 5 %
- metric: Wall time for a temperature scan of 30 points, one 64-core CPU node
  goal: ≤ 3 h
- metric: Agreement for a second metal, not in the calibration set, relative error at room temperature
  goal: ≤ 10 %
compute: Momentum grid sums for electrons and phonons, with a coupling calculated once and reused. A CPU node is enough for one material.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Open code for electronic structure and phonons, the usual source of the inputs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Heat moves through a metal in two ways: electrons carry it, and the lattice vibrations, called phonons, carry it too. In good metals, electrons dominate. In some metals and alloys, phonons are important, and the two channels can interact through scattering.

Computing the total heat conduction needs both channels with a consistent treatment of their coupling. Many estimates add the two channels by hand, and that can be wrong when electrons and phonons scatter off each other.

The task is a solver that gives the electronic and phonon thermal conductivities together, with their coupling included, for a metal described by first-principles inputs. It should agree with a converged reference on calibration metals and should predict a held-out metal correctly.

## Why it matters

Engineers who design metal films, heat sinks and thermal contacts need the total thermal conductivity. A consistent solver lets them judge which channel limits heat flow in their design.

## The benchmark

Status: **needed**.

Reference data come from a converged reference calculation of electron and phonon transport for a set of calibration metals, and from measured room-temperature values for a held-out metal. The benchmark uses metals fixed after the code is frozen, and a second set kept back for the final check. The harness reports the total conductivity error, the channel split, and the scan time on one reference node.

## What exists today

Phonon thermal conductivity calculations are mature for insulators and many crystals. Electronic thermal conductivity in metals is often estimated from the Wiedemann-Franz law, which can fail in correlated or alloyed metals. Combined electron and phonon calculations exist but are costly and often tied to one material.

## Where to start

- Reproduce the phonon conductivity of a simple insulator with a reference code.
- Compute the electronic conductivity of a simple metal, and compare with the Wiedemann-Franz estimate.
- Add the electron-phonon scattering, and find which channel limits the heat flow.
- Test on a metal that was not used in calibration.

## What counts

Meeting the total conductivity target on the held-out metal earns full credit. A solver that gets each channel right for one metal earns partial credit.
