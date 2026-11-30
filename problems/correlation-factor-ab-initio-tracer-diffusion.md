---
id: correlation-factor-ab-initio-tracer-diffusion
title: Correlation factors for tracer diffusion from first-principles barriers
short: A method that corrects diffusion predictions for the fact that a vacancy often returns to the atom it just moved, a correction that changes the answer by large amounts.
field: materials
tags:
- correlation-factor
- tracer-diffusion
- vacancy
- kinetic-monte-carlo
- alloys
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Predicted tracer diffusion in alloys would be corrected for vacancy return hops automatically, closing a gap between simulated and measured values.
target:
- metric: Correlation factor for tracer diffusion in six pure fcc and bcc metals, against measured or high-accuracy simulated values, mean relative error
  goal: ≤ 5 %
- metric: Tracer diffusion coefficient for one dilute fcc alloy against measured tracer experiments, factor error
  goal: within a factor of 1.5
- metric: Wall time to compute the correlation factor for one dilute alloy with a barrier table of 20 hops, one 64-core CPU node
  goal: ≤ 12 h
compute: A barrier table of 20 hops per alloy, each from DFT or a learned model, plus a few hours of kinetic Monte Carlo sampling per temperature.
starting_points:
- name: ASE
  url: https://wiki.fysik.dtu.dk/ase/
  note: Builds the crystals and nudged elastic band paths for the barrier table.
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Provides DFT barriers for the hops in the table.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a vacancy moves an atom, the vacancy often hops back and swaps the atom again, so the atom does not travel as far as a random walk would suggest. This effect is described by a correction called the correlation factor, and it can change the predicted diffusion by a large fraction. Many studies neglect it or estimate it roughly, which can explain part of the gap between simulated and measured diffusion.

This problem asks for a method that computes the correlation factor directly from a table of first-principles barriers for hops of a vacancy in a dilute alloy. The method should give the right factor for pure metals, where high-accuracy values are known, and the right tracer diffusion for a dilute alloy against measurements.

The difficulty is that the correlation factor depends on many hop barriers at once, so the barrier table must be complete and accurate for the result to be meaningful.

## Why it matters

Researchers modelling diffusion in alloys for heat treatment or nuclear materials need tracer diffusion values that match experiments. On day one they would compute the correction for their alloy and use it to correct a simulated diffusion coefficient before comparison.

## The benchmark

Status: **needed**.

High-accuracy correlation factors for six pure metals come from published simulations and measurements, with fixed settings. Tracer diffusion for one dilute fcc alloy is compared with measured tracer data from the literature. A held-out set of barrier tables for three further alloys is kept by the benchmark keepers and revealed after the method is frozen. Reference hardware is one 64-core CPU node.

## What exists today

Correlation factors for simple lattices are known analytically or from kinetic Monte Carlo, and several codes compute them for alloys. Barrier tables are often incomplete, and the uncertainty of the final tracer diffusion is seldom reported. A method with a complete barrier table and a held-out check is not yet common.

## Where to start

Compute the correlation factor for a pure fcc metal from a simple barrier table, and check it against the known value. Add the bcc lattice. Then add a dilute alloy with a barrier table from DFT for the nearest hops, and check whether more distant hops change the result. Compare the final tracer diffusion with the measured data, and report the sensitivity to each hop.

## What counts

A solution meets the target if the pure-metal correlation factors and the held-out alloy checks meet their goals within the time limit. Partial credit goes to a method that reproduces the pure-metal factors within 5 %.
