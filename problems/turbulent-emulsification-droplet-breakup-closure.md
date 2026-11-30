---
id: turbulent-emulsification-droplet-breakup-closure
title: A rule for how turbulent flow breaks up drops
short: A computer rule that predicts how often turbulent flow splits an oil drop, for use in large mixing simulations.
field: soft-matter
tags:
- emulsification
- droplet-breakup
- turbulence
- closure-model
- mixing
difficulty: 78
benchmark: needed
status: open
reviewed: false
unlocks: Mixer designers could size a process for a target drop size from a simulation of the whole tank, instead of relying on pilot trials.
target:
- metric: Breakup frequency against direct numerical simulation of a single drop in homogeneous isotropic turbulence, on 40 held-out Weber and viscosity ratios
  goal: Within 25 % in every case
- metric: Daughter drop size distribution after one breakup, against the same direct numerical simulations, mean error
  goal: ≤ 15 %
- metric: Cost of one closure evaluation per cell per time step, one 64-core CPU node
  goal: ≤ 1 µs per cell
compute: A few thousand direct numerical simulations of single drops in turbulence are needed to build the reference, which takes a GPU cluster for several weeks. The closure itself is cheap to run.
starting_points:
- name: OpenFOAM
  url: https://openfoam.org
  note: An open computational fluid dynamics toolkit where a breakup closure would be added and tested in a tank-scale case.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Oil drops in a mixer are broken up by turbulent eddies. Drop size sets the emulsion's texture and stability, so mixer designers need to predict it. Full simulations that resolve every drop in a large tank are far too costly. Instead, large simulations use a closure, a rule that gives how often a drop of a given size breaks and what pieces it leaves behind.

The rule is hard to get right. Breakup depends on the drop size compared with the smallest turbulent eddies, on the viscosity of the drop, and on the strength of the surface tension. Existing rules are based on simple scaling arguments and are often checked only at one set of conditions. They can disagree by large factors at high viscosity.

The ask is a breakup closure, fitted to direct simulations of drops in turbulence, that gives the breakup frequency and daughter sizes across a range of conditions. It should be usable in a tank-scale simulation at low cost per cell.

## Why it matters

Process engineers designing mixers and homogenisers for food, paint and fuel emulsions would use it on day one to choose impeller speed and tank layout for a target drop size.

## The benchmark

Status: **needed**.

The reference is a set of direct numerical simulations of single drops in homogeneous isotropic turbulence, covering a range of Weber numbers and viscosity ratios. Forty held-out conditions are drawn after the closure is frozen and are simulated only for testing. The harness compares breakup frequency and daughter size distributions with these simulations, and reports the cost of one closure evaluation on the reference CPU node.

## What exists today

Classical closures from the scaling literature are cheap to evaluate and widely used, but they are often accurate only near the conditions they were fitted to. Some recent work fits closures to simulations, but these are seldom released as tested tools. Full resolved simulations of many drops are too costly for design. No open, validated closure is known to cover the full range well.

## Where to start

Start from a classical breakup rate form and add terms for viscosity and surface tension, fitted to a small part of the direct simulation data. Check the daughter size distribution with a population balance in a simple box, and then in a turbulent tank case. Keep the held-out conditions unused until the form is final. Report the fitted parameters with their ranges.

## What counts

A closure that meets all three lines earns full credit. Partial credit goes to a closure that matches the breakup frequency on the held-out set but misses the daughter size line, or to a closure that is accurate for low-viscosity drops only.
