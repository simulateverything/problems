---
id: multicomponent-diffusion-matrix-first-principles
title: Diffusion coefficient matrices for multicomponent alloys from first principles
short: A method that predicts how several different atoms diffuse together in one alloy, including the cross-effects where one element drags another.
field: materials
tags:
- multicomponent-diffusion
- diffusion-matrix
- alloys
- first-principles
- transport
difficulty: 78
benchmark: needed
status: open
reviewed: false
unlocks: Multicomponent diffusion, which controls segregation and long-term stability of complex alloys, could be predicted for a new composition before any long diffusion anneal is run.
target:
- metric: Interdiffusion coefficients for a ternary fcc alloy against measured diffusion couple data, mean relative error
  goal: ≤ 50 %
- metric: Share of diagonal and off-diagonal diffusion matrix elements, for two alloys against measured values, that have the correct sign and lie within a factor of 3
  goal: ≥ 90 %
- metric: Wall time for one matrix at one temperature for a ternary alloy with a 10⁵-site kinetic model, one 64-core CPU node
  goal: ≤ 72 h
compute: Barrier tables from DFT or a learned model, a few hundred hops for a ternary alloy, plus kinetic Monte Carlo runs at several compositions and temperatures.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Computes the DFT barriers for the hops in the kinetic model.
- name: ASE
  url: https://wiki.fysik.dtu.dk/ase/
  note: Sets up the alloy supercells and nudged elastic band paths.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In an alloy with three or more elements, each atom's motion affects the others. One element can drag another along, or move against the flow, so the simple diffusion coefficient of one element is not enough. The full diffusion matrix captures these cross-effects. Measuring it needs long diffusion experiments, and simulations usually fit it from a few cases, which limits what can be predicted.

This problem asks for a method that takes first-principles barriers for a ternary fcc alloy, builds a kinetic model over several compositions, and predicts the full diffusion matrix at a stated temperature. The predictions should match measured interdiffusion for one ternary alloy, and give the correct signs for the off-diagonal terms for two alloys.

The difficulty is that the matrix depends on many barriers and on their correlations, so small errors can change the sign of a cross-term.

## Why it matters

Metallurgists designing multicomponent alloys need to know how fast the elements segregate and whether a coating will stay uniform over years of use. On day one they would compute the matrix for a candidate alloy and check the predicted segregation tendency.

## The benchmark

Status: **needed**.

Interdiffusion coefficients come from published diffusion-couple measurements for one ternary fcc alloy, and the diffusion-matrix signs from two further alloys. Barriers use DFT with fixed settings. The held-out alloys and their measurements are kept by the benchmark keepers and revealed after the method is frozen. Reference hardware is one 64-core CPU node for the kinetic model.

## What exists today

Multicomponent diffusion is modelled in some CALPHAD-based kinetics tools, and a few first-principles studies have computed diffusion matrices for ternary systems. Agreement with measurement is usually shown for one system, and the sensitivity to barrier errors is seldom quantified. A benchmarked first-principles method for several alloys is not yet established.

## Where to start

Begin with a binary fcc alloy and compute its tracer and chemical diffusion, checking against measured values. Add a third element, first with a small set of barriers and then with the full set. Compare the sign of each off-diagonal term with the measurement, and record which barriers control it. Then compute the matrix for a held-out alloy and compare, keeping a log of sensitivities.

## What counts

A solution meets the target if the held-out interdiffusion and sign-correctness goals hold within the time limit. Partial credit goes to a method that predicts the correct diffusion matrix signs for one ternary alloy with a measured reference.
