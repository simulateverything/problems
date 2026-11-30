---
id: reduced-mechanism-generator-error-control
title: Automatic reduced chemistry with error control for fuel blends
short: A tool that shrinks a large fuel chemistry model into a smaller one that still gets flame speed and ignition timing right.
field: fluids
tags:
- combustion
- chemical-kinetics
- mechanism-reduction
- flames
- fuel-blends
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Engineers could test new fuel blends in full engine and combustor simulations, because a reduced model runs far faster than the detailed one it came from.
target:
- metric: Laminar flame speed error vs the detailed mechanism, 200 fuel-air mixtures from 0.7 to 1.3 equivalence ratio, held-out set, computed on one 32-core CPU node
  goal: ≤ 2% maximum
- metric: Ignition delay error vs the detailed mechanism, 1000 K to 1600 K, 10 to 40 bar, held-out set
  goal: ≤ 5% maximum
- metric: Species count of the reduced mechanism, against the detailed mechanism
  goal: ≤ 1/10 of detailed
- metric: Wall time to generate one reduced mechanism, one 32-core CPU node
  goal: ≤ 24 h
compute: One 32-core CPU node for days per fuel family, plus a detailed reference mechanism with hundreds to thousands of species to reduce from.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A detailed fuel mechanism can have thousands of reactions. Each one must be solved at every point of a simulation, which makes full-chemistry engine and combustor runs too slow for design work. Reduction methods remove species and reactions that matter little for the conditions of interest, and keep the rest.

The difficulty is that a reduced model is only useful if its errors are known. Flame speed and ignition timing can drift badly when the mixture, pressure or temperature moves away from the conditions used to build the reduction. The problem asks for a reducer that takes a detailed mechanism, a range of conditions and an error limit, and returns a small mechanism with error bounds that hold on conditions it has not seen.

## Why it matters

Combustion engineers and gas turbine designers. On day one they would run a reduced model for a new fuel blend in a full combustor or engine simulation, to see how it burns, instead of waiting weeks for a detailed run.

## The benchmark

Status: **needed**.

Reference values come from the detailed mechanism, computed with the same reference solver for flame speed and ignition delay. Held-out part: fuel blends and conditions chosen and frozen before the reducer is run, so it cannot be tuned to the test points. Reference hardware is one 32-core CPU node. The harness reports the worst case error on each held-out point, the species count and the generation time.

## What exists today

Directed relation graph methods and their error-controlled variants are in open codes and are widely used for small hydrocarbon fuels. They work well for a single fuel at fixed conditions. Coverage across wide blends, pressures and temperatures is patchy, and error bounds are often checked only on the conditions used to build the reduction.

## Where to start

Begin with a detailed mechanism for a simple fuel, such as methane or propane, and implement a directed relation graph reduction with an error threshold on ignition delay and flame speed. Use Cantera to compute reference values. Test the reduced model on conditions outside the training range. Then add a step that tightens the threshold where errors are largest. Measure how species count and error change as the threshold moves, and move to a two-fuel blend once the single-fuel case passes.

## What counts

Meeting all four targets on held-out blends and conditions earns full credit. A reducer that meets the flame speed target on one fuel, with error reported on held-out conditions, earns partial credit.
