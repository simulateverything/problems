---
id: photoinduced-pairing-simulator
title: A simulator for light-enhanced pairing in driven lattice models
short: A simulator that tests whether a light pulse can make a material pair its electrons more strongly, a claim that is still disputed.
field: quantum-matter
tags:
- photoinduced superconductivity
- driven pairing
- hubbard model
- time-dependent
- light-matter
difficulty: 85
benchmark: needed
status: open
reviewed: false
unlocks: Theory could give a clear verdict on whether light can enhance pairing, and say which materials and drives are worth testing.
target:
- metric: Pair correlation after a pulse vs a converged reference method on a 6 × 6 driven Hubbard model, relative error
  goal: ≤ 5 %
- metric: Long-time stability, error growth over 30 units of time, same model
  goal: Error stays below 5 % for the full run
- metric: Wall time for one pulse on a 6 × 6 lattice, one H100 GPU
  goal: ≤ 24 h
compute: Long real-time runs on a two-dimensional lattice with strong interactions, usually in a wide range of parameters. A GPU and a large CPU reference run are both needed, and the reference method may take weeks.
starting_points:
- name: ITensor
  url: https://itensor.org
  note: Tensor network tools with time evolution, useful for checking one-dimensional and narrow-cylinder cases.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Some experiments report that a light pulse can briefly raise the pairing or superconducting signal in a material, even above its usual transition temperature. Theorists have proposed several mechanisms, such as the pulse shifting phonon modes, or changing the balance of interactions. Which of these is correct is not yet settled.

The task is a simulator that answers the question for a standard model. It should take a driven two-dimensional Hubbard model, follow it in real time, and report the pair correlation before, during and after the pulse. The answer must hold for long enough times that a claimed enhancement can be separated from a transient artefact.

Because real-time two-dimensional calculations are hard to control, the tool must report its error at each step, and must be checked against a converged reference on lattices where that reference exists.

## Why it matters

Theorists who work on photoinduced phases and experimentalists who look for them need an honest answer for a standard model. A reliable simulator would say whether a pulse enhances pairing in that model, and under which drive, so that experiments can aim at the right regime.

## The benchmark

Status: **needed**.

Reference data come from a converged calculation on a 6 by 6 driven Hubbard lattice, run with a method whose error is bounded for that size. The benchmark uses pulse parameters fixed after the code is frozen, and a second set held back until the final check. The harness reports the pair correlation error over time, the long-time stability, and the wall time for one pulse on one reference GPU.

## What exists today

Time-dependent calculations for driven two-dimensional Hubbard models exist, but they are limited to short times or small lattices, and their results for pairing are not consistent across methods. Some one-dimensional and narrow-cylinder results are reliable. There is no accepted, benchmarked verdict on enhancement in two dimensions.

## Where to start

- Start with a one-dimensional driven Hubbard chain, where reliable real-time references exist, and test the pair correlation.
- Extend to narrow cylinders, and find where the error becomes too large to trust.
- Build a two-dimensional code, checked on a 4 by 4 lattice against a converged reference.
- Run the 6 by 6 case with an error budget reported at each step, and report which drives give enhancement.

## What counts

A reliable verdict on enhancement, checked on the held-out drives and with error bounds, meets the target. A verified real-time code on a 4 by 4 lattice with honest error reporting earns partial credit.
