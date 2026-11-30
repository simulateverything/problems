---
id: conservative-multispecies-mixing-solver
title: Mass-conserving mixing solver for many chemical species
short: A numerical method that moves many chemical elements through a star's layers without creating or losing any mass.
field: astrophysics
tags:
- mixing
- diffusion-solver
- conservation
- stellar-interiors
- numerical-methods
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Stellar evolution codes could mix dozens of species at once, with a guarantee that total mass is conserved, so chemistry errors stop building up over long runs.
target:
- metric: Total mass of 20 species over 10⁴ time steps, relative drift
  goal: ≤ 1e-12
- metric: Mixed-region abundance profiles vs a fine-grid reference solution, RMS error
  goal: ≤ 1%
- metric: Wall time for a 2000-zone model over 10⁴ steps, one CPU core
  goal: ≤ 60 s
compute: A few CPU cores for development. Testing runs take seconds to minutes on a laptop.
starting_points:
- name: MESA documentation
  url: https://docs.mesastar.org
  note: A stellar code with an existing mixing and chemistry solver to compare against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Inside a star, mixing moves chemical elements from one layer to another, and each mixing process is written as a diffusion term. Solving diffusion for a few species is routine. Solving it for dozens of species, with the nuclear reactions running at the same time, is harder. Small errors in the numerical method can make the total mass drift, which over a long evolution can change the predicted surface chemistry. The task is to write a mixing solver that conserves the total mass of every element exactly, handles very different diffusion speeds, and stays accurate in regions where the mixing changes quickly. It must also couple cleanly with a reaction network.

## Why it matters

Stellar modellers who track the chemistry of many species, from surface abundances to the products of core burning, need a mixing step they can trust. A solver that conserves mass lets them run long evolution sequences without a hidden leak.

## The benchmark

Status: **needed**.

Reference data come from fine-grid solutions of the same diffusion problems, computed with a much smaller time step. Test problems include stiff mixing between regions with different diffusivities and a moving convective boundary. They are generated after the solver is frozen, so no test case was used in development. The harness reports the total mass drift over the run, the profile error against the fine-grid reference, and wall time on one CPU core.

## What exists today

Stellar evolution codes use implicit diffusion solvers that conserve mass to a few parts in a million over typical runs. This is accurate enough for most work but is not exact, and drift accumulates in long calculations with many species. Dedicated conservative schemes exist in other fields, and few have been adapted and tested for stellar interiors.

## Where to start

Begin with two species in a diffusion problem with a known analytic solution. Write the discrete equations in flux form, so that the total mass is a sum of cell values that the update cannot change. Use an implicit time step and check that the drift is at round-off level. Add the other species and then the coupling to a reaction network.

## What counts

Meeting the target means keeping total mass drift at 10⁻¹² or below over 10⁴ steps, with profile error under 1% and a 60-second run time. Partial credit goes to a solver that conserves mass exactly but is slow, or one that is fast and conservative on two species only.
