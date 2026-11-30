---
id: emulsion-coalescence-lattice-boltzmann-surfactant
title: Simulating two oil drops merging in water with surfactant
short: A computer model of two oil drops in water that meet, press together and either merge or stay apart.
field: soft-matter
tags:
- emulsion
- coalescence
- lattice-boltzmann
- surfactant
- droplets
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Emulsion designers could test how a surfactant change affects whether drops merge, the step that sets how long a mayonnaise, cream or paint stays stable.
target:
- metric: Film drainage time before rupture for two drops, against a trusted phase-field or volume-of-fluid solver on the same case, relative error
  goal: ≤ 15 %
- metric: Drop shape and film thickness at the moment of contact, against a high-resolution boundary-integral reference on 30 fresh cases
  goal: Within 5 % in every case
- metric: Wall time for a two-drop run with 200 drop diameters of domain, one H100 GPU
  goal: ≤ 30 min
compute: One H100 GPU per run, with several hours for each case at fine resolution. The surfactant chemistry is modelled as a small set of transport and adsorption rules, so no atomic input is needed.
starting_points:
- name: Basilisk
  url: http://basilisk.fr
  note: An adaptive, two-phase flow solver that is a useful reference for drop coalescence checks.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An emulsion is a set of oil drops in water, or water drops in oil. Two drops that meet can either stay apart or merge, and the thin liquid film between them decides which. The film drains slowly, and it can rupture when it gets thin enough. Surfactants and particles coat the drop surfaces, and they slow the drainage. The result is that a small change in chemistry can change the whole emulsion.

The physics is a coupled problem. Two-phase flow must be solved near the film, where the length scales are tiny compared with the drops. Surfactant moves along the interface and changes the surface tension where it is dense. The rupture itself depends on molecular forces that are hard to model on a grid.

The ask is a GPU lattice Boltzmann model with surfactant transport that predicts drainage time and rupture for two drops. It should match a trusted two-phase solver on fresh cases and handle the rupture step with a clear rule that does not depend on the grid.

## Why it matters

Formulators of foods, paints and cosmetics would use it on day one to test whether a surfactant change will stop drops merging. The output would show which of several candidate chemistries gives the most stable emulsion for a given mixing process.

## The benchmark

Status: **needed**.

The reference is a trusted phase-field or volume-of-fluid solver run on the same two-drop geometry, with the same surfactant law. The fresh test set has 30 cases with varied drop size, viscosity ratio and surfactant strength, generated after the code is frozen. The boundary-integral reference is used for the drop shape at contact. The harness reports drainage time, film thickness and shape errors, and the wall time on one H100 GPU.

## What exists today

Two-phase codes such as Basilisk and OpenFOAM can simulate drop coalescence, but film rupture and surfactant transport at small scales are hard for them, and each case is expensive. Research models of drainage are often one-dimensional and do not capture shape. No open, tested tool covers the full set of steps for surfactant-laden drops at the cost needed for design work.

## Where to start

Start from a two-phase lattice Boltzmann model with a sharp interface and a surfactant transport equation on the interface. Check drainage between two rigid spheres against the analytic thin-film result first. Add the surfactant adsorption law next, and compare against the reference solver on a few cases before the fresh test set is used. Treat the rupture criterion as a fitted parameter only on the training cases.

## What counts

A code that meets all three lines earns full credit. Partial credit goes to a correct drainage model for clean drops that meets the first line, or to a surfactant model that matches drainage but misses the timing line.
