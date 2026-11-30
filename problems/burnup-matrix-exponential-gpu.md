---
id: burnup-matrix-exponential-gpu
title: A GPU burnup solver for fuel depletion chains
short: A fast solver that updates the isotopic makeup of reactor fuel as it burns, for thousands of fuel regions at once.
field: nuclear
tags:
- burnup
- depletion
- gpu
- fuel-cycle
- matrix-exponential
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Fuel designers and waste analysts could track the isotopes in every fuel region over a full cycle, instead of a few representative regions.
target:
- metric: Isotopic concentrations vs a reference depletion solver on 50 fresh burnup problems, maximum relative error for isotopes above 10⁻⁶ atom fraction
  goal: ≤ 1 %
- metric: Conservation of total heavy metal over a full cycle, worst relative error
  goal: ≤ 10⁻⁶
- metric: Wall time for 10⁴ fuel regions for a 1000-day cycle with a 200-nuclide chain, one H100 GPU
  goal: ≤ 10 min
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: A matrix exponential or rational approximation for each fuel region at each burnup step. Light per region but large in total.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

As fuel burns, its isotopes change, and some of them absorb neutrons, which changes the neutron balance of the core. Depletion codes solve a large set of coupled equations for the isotope amounts, one set for each fuel region and each time step. The equations are stiff because some isotopes change in seconds and others over years. Standard solvers are accurate but slow when many regions are needed. The ask is an open solver that handles large chains on a GPU, conserves the heavy metal, matches a reference depletion solver on fresh problems, and runs fast enough for full-core fuel tracking.

## Why it matters

Fuel cycle and waste analysts need the isotopic makeup of fuel regions at the end of each cycle. On day one, a team runs the solver on a core inventory and reads off the isotopes in the discharged fuel.

## The benchmark

Status: **needed**.

Reference values come from an established depletion solver run on fifty fresh burnup problems, generated after the solver is frozen. Benchmark keepers hold back a blind set of these problems, and the author does not see their reference concentrations. The harness compares isotope amounts above the threshold, checks heavy metal conservation, and times 10⁴ fuel regions on one H100 GPU.

## What exists today

Standard depletion solvers, such as the Chebyshev rational approximation method used in several codes, are accurate and well tested. Their cost on CPU is acceptable for a few regions but limits full-core tracking. GPU versions are uncommon, and most are built into a larger code.

## Where to start

Take a small depletion chain of about 30 nuclides and a simple flux. Implement the Chebyshev rational approximation of the matrix exponential on one fuel region, and compare with the reference. Then batch the regions on the GPU. Check conservation at each step. Extend the chain to 200 nuclides once the small case matches.

## What counts

Meeting the target means passing all four lines on the blind problems. Partial credit goes to a GPU solver that matches the reference concentrations within 2 % for a 30-nuclide chain and conserves heavy metal.
