---
id: chiral-matrix-element-generator
title: Open generator for chiral potential matrix elements
short: A code that turns chiral nuclear forces into the matrix elements that many-body solvers read, in a standard format.
field: nuclear
tags:
- matrix-elements
- chiral-eft
- harmonic-oscillator-basis
- ab-initio
- interaction-files
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Groups could generate interaction files for any chiral potential and basis size on demand, without porting old code each time.
target:
- metric: Two-nucleon matrix elements vs. a trusted reference generator, all partial waves up to the stated cut, same basis
  goal: ≤ 10⁻⁸ absolute
- metric: Wall time for a model space with 14 major oscillator shells, one 64-core CPU node
  goal: ≤ 2 hours
- metric: 'Test: output file is read without change by two standard many-body codes'
  goal: Pass
compute: A few hours of CPU time per potential and basis. Needs a CPU node and a trusted reference generator for checks.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Ab initio codes do not work with chiral forces directly. They need matrix elements, which are integrals of the potential over a chosen set of basis states. Generating these integrals is a large job, and it depends on the basis, the cut-offs, and the regulator. Each group has its own generator, and many of these are hard to run or to check. The problem asks for an open generator that takes a chiral potential definition, builds the two-nucleon and, where needed, three-nucleon matrix elements in a chosen oscillator basis, and writes them in a standard format. Its results should agree with trusted codes to a tight numerical tolerance.

## Why it matters

Users of ab initio codes who want to try a new chiral potential would use it to produce the input without writing their own generator. On day one, a user defines a potential, picks a basis size, and runs a many-body calculation with the output.

## The benchmark

Status: **needed**.

Reference matrix elements come from an established generator for the same potential and basis. The benchmark fixes a set of potentials and basis sizes before the freeze, and a held-out set of potentials, chosen by the benchmark keepers after the freeze, is used for the final check. The harness compares every element with the reference, times the generation on one 64-core CPU node, and tests that two standard many-body codes read the output and give the same ground-state energy.

## What exists today

Several research groups have their own generators for chiral two-nucleon and three-nucleon matrix elements in oscillator bases. These are accurate, but they are seldom distributed as open tools with documentation and a standard format. Users often rely on files shared by colleagues, which makes it hard to reproduce results. The main gap is not the physics but the packaging and checks.

## Where to start

Pick one chiral two-nucleon potential, and implement the integral for the lowest partial waves in a small oscillator basis. Compare each element with a reference generator that you have access to, and fix any mismatch first. Extend to more partial waves and to larger basis sizes, timing each step. Then add the three-nucleon terms in a truncated form. Write the output in a documented format, and test that two codes read it.

## What counts

The target is met when the two-nucleon elements agree with the reference to 10⁻⁸ for the stated partial waves, the 14-shell run fits the time limit, and two codes read the output. Partial credit goes to correct two-nucleon elements for the lowest partial waves only, with the format documented.
