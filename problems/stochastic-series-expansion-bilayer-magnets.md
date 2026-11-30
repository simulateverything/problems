---
id: stochastic-series-expansion-bilayer-magnets
title: A stochastic series expansion code for bilayer quantum magnets
short: A Monte Carlo code for two coupled layers of quantum spins, designed to give accurate low-temperature properties with error bars.
field: quantum-matter
tags:
- stochastic-series-expansion
- quantum-magnets
- bilayer
- monte-carlo
- spin-models
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Experimentalists studying coupled-layer magnets could compare magnetic susceptibility and specific heat with a model at low temperature, without a sign problem.
target:
- metric: Uniform susceptibility of a bilayer Heisenberg model at a fixed temperature, against a converged reference, relative error
  goal: ≤ 0.5%
- metric: Ground-state energy per spin on a 16×16×2 bilayer, against a converged reference, relative error
  goal: ≤ 10⁻³
- metric: Wall time for one 16×16×2 run to 0.1% statistical error at low temperature, one 16-core CPU node
  goal: ≤ 6 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few CPU-hours per point on one node. Lower temperatures and larger lattices scale up the cost.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many quantum magnets are made of layers of spins, with coupling inside each layer and between layers. Their magnetic response at low temperature is a sensitive test of the model. Stochastic series expansion is a Monte Carlo method for such spin models that is free of the sign problem when the coupling is not frustrated.

The main difficulties are the autocorrelation of the sampling and the need to pick the expansion order. Both affect the error bars, and poor control of them can make a result look more precise than it is.

The task is to write an expansion code for a bilayer spin model that reports observables with honest error bars. It should match converged references for susceptibility and energy and run within the time limit on a small CPU node.

## Why it matters

Experimental and theory groups studying coupled-layer magnets would use it on day one to compare measured susceptibility with a model that includes the interlayer coupling.

## The benchmark

Status: **needed**.

The reference values come from a converged run of a trusted Monte Carlo code on the same bilayer models, which are sign-free. The benchmark keepers choose held-out interlayer couplings and temperatures after the code is frozen, and check them with the independent code. Reference hardware is one 16-core CPU node. The harness reports the observable errors, the error-bar coverage on repeated runs and the run time.

## What exists today

Stochastic series expansion is standard for unfrustrated spin models and is implemented in several open codes. Autocorrelation control is well understood, but error bars are often reported without a coverage check. Bilayer and multilayer models are routinely studied, though not with a documented benchmark.

## Where to start

Implement the expansion for a single Heisenberg layer and reproduce its known susceptibility. Add the second layer and the interlayer coupling, and check the energy against a reference at one size. Tune the expansion order and the update scheme, and measure the autocorrelation time. Then compare the held-out results with the reference.

## What counts

Meets the target if the susceptibility, energy and time lines hold on held-out models, with error bars that cover the reference on repeated runs. Partial credit goes to exact agreement on a single layer and to a bilayer result within 2% of the reference.
