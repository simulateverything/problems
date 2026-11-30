---
id: second-order-lpt-initial-conditions
title: Second-order Lagrangian initial conditions with exact transfer functions
short: A method that moves starting particles with a second-order rule, so they match the growth of structure more closely than the simpler first-order rule.
field: cosmology
tags:
- initial-conditions
- lagrangian-perturbation-theory
- transfer-function
- n-body
- cosmology
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Simulations could start closer to the right state, so the first part of each run is less biased.
target:
- metric: Density field at the start of the run, compared with a reference built from exact transfer functions, at k below 0.1 (h/Mpc), measured on one 64-core CPU node
  goal: ≤ 0.1% difference
- metric: Power spectrum at z = 0 vs an N-body run started at z = 127 with the same seeds, measured on one 64-core CPU node
  goal: ≤ 0.5% difference at k below 0.3 (h/Mpc)
- metric: Time to build initial conditions for 1024³ particles, one 64-core CPU node
  goal: ≤ 5 min
compute: A CPU node for each set of initial conditions. Reference N-body runs are the main cost.
starting_points:
- name: Quijote simulations
  url: https://quijote-simulations.readthedocs.io
  note: Public suite of N-body simulations, a useful set of reference runs for checking initial conditions.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A simulation can only be as accurate as its starting state. The usual approach moves particles from a uniform grid with the first-order Zel'dovich rule. That rule is good for large scales, but at the start of a run it leaves errors that feed into the later clustering.

Second-order Lagrangian perturbation theory (2LPT) adds a correction that reduces this error. It is standard in many codes, but it depends on how the transfer function that sets the input spectrum is computed. A simple fit can add an error that is larger than the gain from the second order.

The ask: a second-order initial conditions method that uses an exact transfer function and gives a starting state close to a reference run at the scales the run will use.

## Why it matters

Groups using simulations for precision analysis need the start of their runs to be accurate. On day one, a team would generate initial conditions with this method for a set of cosmologies and check the early-time spectra.

## The benchmark

Status: **needed**.

The reference is a set of N-body runs started at a high redshift with the same seeds, using a validated code. The transfer functions come from a standard Boltzmann code. Test seeds are chosen after the method is frozen. The harness measures the early density field against a reference built with exact transfer functions, and the power spectrum at z = 0 on one 64-core CPU node.

## What exists today

Second-order initial conditions are used in most cosmology codes and are well studied. Their accuracy depends on the input transfer function, which many codes take from fits. Errors from fits are small for standard cosmologies but grow for models with unusual features. The effect of the starting redshift on final spectra is often tested only for a few cases.

## Where to start

Begin with a standard 2LPT code and compare its early density field with a reference built from an exact transfer function. Measure how the error depends on the starting redshift. Check the z = 0 spectrum against the N-body reference for several seeds. Then try a fit-free transfer function route and measure its cost. Record the error at each starting redshift so the choice is clear.

## What counts

A solution meets the target when the early field, z = 0 spectrum and build time lines are all met on one 64-core CPU node. Partial credit goes to a method that meets the early field line for cosmologies with standard features, or one that meets the z = 0 line at a single starting redshift.
