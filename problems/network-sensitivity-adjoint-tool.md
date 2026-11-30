---
id: network-sensitivity-adjoint-tool
title: Adjoint sensitivity analysis for nucleosynthesis network rates
short: A method that reports, in one pass, how strongly each reaction rate changes each predicted abundance in a nucleosynthesis run.
field: nuclear
tags:
- sensitivity-analysis
- adjoint
- nucleosynthesis
- reaction-rates
- automatic-differentiation
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Experimentalists and modellers could find the few rates that control a result in minutes, rather than running hundreds of perturbed networks.
target:
- metric: Sensitivities vs finite-difference sensitivities for 200 rates and 20 abundances, one benchmark scenario, mean relative error
  goal: ≤ 2 %
- metric: Cost of all sensitivities vs one network run, on one 64-core CPU node
  goal: ≤ 3 network runs
- metric: Top-10 rate ranking vs the ranking from full finite differences on 5 fresh scenarios, overlap of lists
  goal: ≥ 9 of 10 rates match
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: One forward network run and one adjoint run per scenario. Minutes on a CPU node for a network of a few hundred isotopes.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A reaction network has hundreds of rates, and each one can change the final abundances. The usual way to find which rates matter is to perturb each one, rerun the network, and compare. For a large network that is slow, and the answer depends on the size of each perturbation. An adjoint calculation gives the derivative of every abundance with respect to every rate in one backward pass. The ask is an open tool that computes these sensitivities for a standard network, checks them against finite differences, and reports the most influential rates for each scenario, so that the work of measuring or modelling a rate can be focused.

## Why it matters

Experimental nuclear physicists plan beam and detector time around the rates that matter most. On day one, a physicist runs the tool for one astrophysical scenario and receives a ranked list of rates with error bars to plan a measurement.

## The benchmark

Status: **needed**.

The reference is a finite-difference sensitivity study on the same network, with small and large perturbations, run by the benchmark keepers. Five fresh scenarios form a blind set that the author never sees. The harness compares adjoint and finite-difference sensitivities and checks the top-10 rankings, and it times the cost of all sensitivities against one network run.

## What exists today

Sensitivity studies of nucleosynthesis networks are common in the literature, and most use finite differences or Monte Carlo sampling. Adjoint methods have been used in other fields of computational science. Open tools that apply them to standard astrophysical networks are few.

## Where to start

Write the network right-hand side and its Jacobian with respect to the rates. Derive the adjoint equations, and solve them backward from the final time for each abundance of interest. Check the result against finite differences on a short network first. Then scale to the full network and the blind scenarios.

## What counts

Meeting the target means passing all four lines on the blind scenarios. Partial credit goes to a tool that matches finite differences within 5 % on a small network, with the adjoint run documented.
