---
id: fast-equilibrium-minimiser-multicomponent
title: A fast phase-equilibrium minimiser for multicomponent alloys
short: A solver that finds the phases and compositions in equilibrium for a many-element alloy, quickly enough to scan temperature and composition grids.
field: materials
tags:
- phase-equilibrium
- gibbs-energy
- calphad
- alloys
- solver
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: A metallurgist could map the phases of a five-element alloy over temperature and composition in minutes, instead of hours per point with a slow solver.
target:
- metric: Maximum difference in phase fractions and compositions from pycalphad results, on 1,000 random points of a ternary and a quaternary system
  goal: ≤ 10⁻³ absolute
- metric: Time to compute a 100 × 100 temperature-composition grid for a quinary alloy with 10 candidate phases, one 16-core CPU node
  goal: ≤ 10 min
- metric: 'Pass/fail: the solver reports the same stable phase set as a reference calculation on a held-out set of 50 grid cases'
  goal: Pass
compute: CPU time, minutes per grid on one node. Thermodynamic databases for testing are public, so no new quantum runs are needed.
starting_points:
- name: pycalphad
  url: https://github.com/pycalphad/pycalphad
  note: A reference implementation of CALPHAD-style equilibrium calculations to check against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Calculating which phases are in equilibrium requires minimising the total Gibbs energy of a mixture, subject to mass balance. For a few elements this is quick, but the number of possible phases and compositions grows fast with each added element. Scanning a grid of temperatures and compositions for a complex alloy can then take hours, and that limits how many designs can be explored.

This problem asks for a solver that finds the equilibrium phases and compositions for multicomponent alloys using standard thermodynamic models, and does so fast enough for large grids. It should agree with a trusted reference implementation on random points and give the same stable phase sets on held-out grid cases.

The difficulty is robustness. A fast solver must not miss a phase or get stuck in a false minimum when the composition changes.

## Why it matters

Alloy designers and process engineers use phase maps to choose heat treatments and compositions. On day one they would scan a new alloy family over a grid of temperatures and compositions to see where the useful phases appear.

## The benchmark

Status: **needed**.

The reference is a trusted CALPHAD-style calculation with the same thermodynamic databases, run on 1,000 random points of a ternary and a quaternary system. A held-out set of 50 grid cases for a quinary alloy is labelled by the benchmark keepers after the solver is frozen, with stable phase sets from the reference code. Timing is measured on one 16-core CPU node.

## What exists today

pycalphad and several commercial CALPHAD packages compute equilibria for multicomponent systems, and they are used widely in industry and research. Speed and robustness on large grids are less well documented, and open tools are often slow for many elements. A fast, verified open solver that is checked on held-out grid cases is not yet a common standard.

## Where to start

Start with a binary system and reproduce the reference phase fractions on a small grid. Add a convex minimisation with an active set of phases, and test it on random ternary points. Then add the quaternary and quinary systems with their extra phases. Use a robust starting guess from the previous grid point to speed up the scan. Check every case where the solver disagrees with the reference, and fix the missed phases first.

## What counts

A solution meets the target if all three goals hold on the benchmark sets. Partial credit goes to a solver that is correct for ternary systems and meets the timing goal for them, or to one that matches the reference on all held-out cases but runs slower than the goal.
