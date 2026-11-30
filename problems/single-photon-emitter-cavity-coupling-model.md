---
id: single-photon-emitter-cavity-coupling-model
title: A model of a quantum emitter coupled to a nanocavity
short: A fast model of how a single light source, such as a quantum dot, behaves when it sits inside a tiny optical cavity that shapes its light.
field: photonics
tags:
- quantum-emitter
- cavity-qed
- purcell-effect
- single-photon
- nanocavity
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Quantum photonics groups could test cavity designs for single-photon sources on a computer and choose a layout before fabricating a device.
target:
- metric: Purcell factor and emission rate, against a full-wave Maxwell calculation of the same cavity mode
  goal: Within 10 % of the full-wave result
- metric: Photon indistinguishability from a reduced master equation, against an exact full-Hilbert-space calculation for a few small cavity parameter sets
  goal: Within 0.02 of the exact value
- metric: Wall time for a parameter sweep of 1000 cavity designs, one 64-core CPU node
  goal: ≤ 1 hour
compute: A multi-core CPU node. Each design needs a cavity mode from a full-wave run, which is the main cost, and then a fast quantum model.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A quantum dot is a tiny crystal that emits single particles of light, called photons, on demand. A small optical cavity around it can speed up the emission and send the photons in one direction. Such sources are a key part of quantum communication and of photonic quantum computers.

Designing a cavity has two steps. The first is the optics of the cavity mode, which needs a full-wave solver. The second is the quantum dynamics of the emitter and the light together. The quantum step is often run with tools that are either too slow for many designs or too simple to give correct photon purity and speed. Joining the two steps well is the hard part.

The ask is an open model that takes a cavity mode from a full-wave result and returns the emission rate, the photon collection and the indistinguishability. The quantum part should be checked against exact calculations for small cases. It should run a large set of designs in an hour on a CPU node.

## Why it matters

Quantum optics and photonic chip researchers would use it on day one. They would choose a cavity size and a dot position, and see the expected rate and photon quality, before a long nanofabrication run.

## The benchmark

Status: **needed**.

Reference values for the cavity mode come from full-wave calculations with an open Maxwell solver on a set of standard cavity geometries. Quantum reference values come from exact calculations on small emitter-cavity systems solved in full Hilbert space. A hidden set of cavity geometries that is not released to developers. The harness compares the Purcell factor and indistinguishability with the references, and times the sweep on a reference CPU node.

## What exists today

Full-wave solvers give accurate mode data, but each design costs much compute. Exact quantum solvers can treat small emitter-cavity systems, but not many designs at once. Reduced master-equation models run fast and are widely used, but their accuracy depends on how the dephasing and the environment are treated. Open tools that link full-wave modes to the quantum model in one checked pipeline are still rare.

## Where to start

Choose one cavity type, such as a photonic crystal nanobeam, and compute its mode with an open full-wave code. Extract the mode volume and quality factor, and calculate the Purcell factor. Then write a two-level emitter coupled to the cavity mode with a master equation, and compare the emission rate with the full-wave result. Add loss and pure dephasing, and check indistinguishability against a small exact calculation. Finally, run a sweep over dot positions and cavity sizes.

## What counts

Meeting the target needs the Purcell match, the indistinguishability match and the sweep time together. Partial credit goes to a pipeline that links one full-wave mode to the emission rate, and to a quantum model that matches one exact small-system result.
