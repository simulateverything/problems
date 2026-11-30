---
id: automatic-mpo-builder-lattice-hamiltonians
title: Automatic matrix product operator builder for lattice Hamiltonians
short: A tool that turns a written lattice model into the compact operator form that tensor network codes need, with no hand-coding.
field: quantum-matter
tags:
- matrix-product-operator
- tensor-network
- hamiltonian
- automation
- dmrg
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Anyone could set up a new lattice model in a tensor network code in minutes, so that model studies are limited by physics rather than by coding time.
target:
- metric: Ground-state energy of a 4-leg cylinder Hubbard model, MPO built automatically versus hand-written MPO, same bond dimension, relative difference
  goal: ≤ 10⁻¹⁰
- metric: Time to build the operator for a 6-leg, 3-band model on one 16-core CPU node
  goal: ≤ 10 s
- metric: Fraction of 30 held-out model definitions that build without manual edits
  goal: ≥ 95%
- metric: Licence
  goal: OSI-approved, builds from source
compute: Seconds to minutes on a laptop CPU. The test runs use a small DMRG budget.
starting_points:
- name: TeNPy
  url: https://github.com/tenpy/tenpy
  note: An open library where models are defined from lattice and site rules and turned into operators.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A tensor network code needs the Hamiltonian in a special compact form, called a matrix product operator. Writing that form by hand for each model is slow, and small errors in the sign or the range of a term give results that look plausible. Many new studies are held up by this step, not by the physics.

Automatic builders exist in some codes, but they are often tied to a few model families. Long-range terms, several orbitals and fermion signs each need separate handling, and the output is hard to check.

The task is to write a tool that takes a lattice model written in a simple description and returns a matrix product operator. It must match a hand-written operator to high precision on test models and handle held-out model definitions.

## Why it matters

Physicists testing a new lattice model would use it on day one to get a working tensor network calculation in minutes, rather than spending days on operator bookkeeping.

## The benchmark

Status: **needed**.

Hand-written operators for a set of reference models are the reference. The energies from the automatic and hand-written operators are compared at the same bond dimension, on a 4-leg Hubbard cylinder. The benchmark keepers choose 30 held-out model definitions after the tool is frozen, and they check the builds without manual edits. Reference hardware is one 16-core CPU node. The harness reports the energy difference, build time and success rate.

## What exists today

Several tensor network libraries include tools that build operators from lattice definitions, and these cover common models well. Support for fermions with several orbitals and long-range terms is less uniform. Errors in custom models are often found only after a long run.

## Where to start

Define a spin-1/2 chain in a simple form and generate its operator, then compare with a hand-written version. Add fermionic sites and the Hubbard interaction, and check on a two-leg cylinder. Extend to a three-band model and to long-range terms. Test the builder on a list of model definitions and record the failures.

## What counts

Meets the target if the energy, build time and success-rate lines hold on the held-out definitions. Partial credit goes to exact agreement with hand-written operators for spin chains and to a correct Hubbard cylinder build.
