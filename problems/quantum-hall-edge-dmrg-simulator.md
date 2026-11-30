---
id: quantum-hall-edge-dmrg-simulator
title: A DMRG simulator for interacting quantum Hall edge states
short: A simulator for the edge of a quantum Hall system with interactions, where edge modes are hard to track with simpler methods.
field: quantum-matter
tags:
- quantum-hall
- edge-states
- dmrg
- interacting-electrons
- topological-phases
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Experimentalists could predict edge transport and tunnelling in fractional Hall devices from a solved edge model, not only from a free-electron picture.
target:
- metric: Edge conductance of a ν = 1/3 Laughlin edge on a 40-site strip, against the exact quantised value, relative error
  goal: ≤ 1%
- metric: Edge velocity and level spacing for a 60-site edge, against a converged reference at higher bond dimension, relative error
  goal: ≤ 5%
- metric: Wall time for one ground-state search on a 60-site edge at bond dimension 1000, one 32-core CPU node
  goal: ≤ 24 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few CPU-days per parameter point on one node. Bond dimension drives the cost.
starting_points:
- name: TeNPy
  url: https://github.com/tenpy/tenpy
  note: An open library for one-dimensional tensor network calculations, which can be adapted to edge chains.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A two-dimensional quantum Hall system has gapless modes that run along its edge. For fractional states, these edge modes are made of interacting electrons, and their behaviour is not the simple free-particle one. The conductance is still quantised, but the edge velocity and the spectrum depend on the interaction in ways that matter for experiments.

The edge can be mapped to a chain, which makes DMRG a natural tool. The chain is long and the modes are gapless, so convergence is slow, and boundary effects from the finite strip can be mistaken for physics.

The task is to build a DMRG simulator for the edge of a Laughlin state, with the chain set up so that the conductance and velocity can be extracted with error bars. It should match the exact quantised conductance and a converged reference on held-out interactions.

## Why it matters

Experimentalists studying fractional edge transport would use it on day one to get the edge spectrum and velocity for a given interaction, to compare with tunnelling and conductance data.

## The benchmark

Status: **needed**.

The quantised edge conductance of the Laughlin state is known exactly and is the reference for the conductance test. The velocity and spectrum are compared with a converged reference from the same code at higher bond dimension and an independent code, on held-out interactions chosen by the benchmark keepers after the simulator is frozen. Reference hardware is one 32-core CPU node. The harness reports the conductance error, the velocity error and the run time.

## What exists today

Edge DMRG for fractional quantum Hall states is used in research papers, typically for short edges with a few modes. The gapless spectrum makes convergence slow, and boundary effects are hard to separate. Open simulators with documented convergence for long edges are not standard.

## Where to start

Set up a short Laughlin edge as a chain and check the conductance against the exact value. Add the interaction and track the velocity as bond dimension grows. Extend to 60 sites and test the boundary conditions. Compare with the independent code on the held-out interactions and report where the velocity does not converge.

## What counts

Meets the target if the conductance, velocity and time lines hold on held-out interactions. Partial credit goes to the exact conductance on a short edge and to a velocity converged within 5% on a 40-site edge.
