---
id: nuclear-matter-liquid-gas-boundary
title: A calculator for the liquid-gas boundary of asymmetric nuclear matter
short: A tool that finds the density and proton fraction where nuclear matter separates into dense and dilute phases, as in a collapsing star.
field: nuclear
tags:
- nuclear-matter
- phase-diagram
- liquid-gas
- symmetry-energy
- supernova
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Supernova modellers could use one consistent phase boundary for the matter in collapse simulations, and check it against heavy-ion data.
target:
- metric: Critical temperature and density vs a reference calculation for 20 fresh nuclear models, mean relative error
  goal: ≤ 3 %
- metric: Coexistence boundary at 5 proton fractions vs the reference, mean absolute error in density
  goal: ≤ 0.002 fm⁻³
- metric: Wall time for the full boundary for one model, one 8-core CPU node
  goal: ≤ 10 min
- metric: 'Thermodynamic check: fraction of boundary points where the two phases have equal pressure and chemical potential'
  goal: ≥ 99 %
compute: A thermodynamic minimisation of the free energy at many temperatures and proton fractions, for each model. Minutes on a CPU node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Nuclear matter can separate into a dense liquid and a dilute gas, in the way water and steam do. The boundary of this separation depends on the temperature, the density and the proton fraction. It sets where matter becomes unstable in a collapsing star, and where clumps form in heavy-ion collisions. The boundary is found by requiring equal pressure and chemical potential in both phases. Many calculations use a single symmetric matter model, and the effect of unequal numbers of neutrons and protons is often approximated. The ask is an open calculator that finds the full boundary for asymmetric matter, checks the thermodynamic conditions, and reports the critical point with an error estimate.

## Why it matters

Supernova and heavy-ion modellers need the boundary to know where their matter is unstable. On day one, a modeller takes the boundary for their model and checks the regions where the simulated matter separates.

## The benchmark

Status: **needed**.

Reference values come from published calculations of the liquid-gas boundary for a set of nuclear models, using standard thermodynamic methods. Twenty fresh models form a blind, held-out set kept by benchmark keepers, and the author does not see their reference results. The harness compares critical points and coexistence densities, checks the equal pressure and chemical potential condition, and times one model on an 8-core CPU node.

## What exists today

Liquid-gas boundaries of nuclear matter have been computed for many models, and they agree on the symmetric matter case. For asymmetric matter, the results depend strongly on the symmetry energy and are less consistent. Few open calculators give the full boundary across proton fractions with a stated check.

## Where to start

Compute the boundary for symmetric matter in one model, and compare with the published result. Then add a small proton fraction and track how the boundary moves. Check equal pressure and chemical potential at each point. Extend to five proton fractions, and then to the blind models.

## What counts

Meeting the target means passing all four lines on the blind models. Partial credit goes to a calculator that reproduces the symmetric matter critical point within 3 % and gives the boundary for at least three proton fractions.
