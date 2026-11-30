---
id: plasma-cvd-film-chemistry-simulator
title: Simulator for film chemistry in plasma-enhanced deposition
short: A model of the chemical reactions on a surface during plasma deposition, which decide how dense and how hydrogen-rich the film becomes.
field: materials
tags:
- plasma-cvd
- reactive-md
- amorphous-films
- surface-chemistry
- thin-films
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: Device makers could predict the density and hydrogen content of a barrier or passivation film for a new plasma recipe, and cut the number of test wafers.
target:
- metric: Hydrogen content of amorphous silicon films against measured values for held-out recipes
  goal: Error ≤ 2 atomic %
- metric: Film density against measured density for the same films
  goal: Error ≤ 3 %
- metric: Wall time to grow a 2 nm film of amorphous silicon, one H100 GPU
  goal: ≤ 24 hours
compute: Long reactive runs on a GPU for each recipe, plus data from electronic-structure reference calculations for the reaction rates. This is the expensive part.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: A widely used molecular dynamics code that includes reactive force fields and deposition tools.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Plasma-enhanced chemical vapour deposition grows films such as silicon nitride and amorphous silicon at low temperature. Ions and radicals from the plasma hit the surface, and the film's density, hydrogen content and stress depend on which reactions happen there. Those reactions are fast and happen on the surface, which makes them hard to watch.

Reactive molecular dynamics can follow the atoms, but its force fields must describe the chemistry correctly, and a film must grow for long enough to reach a realistic thickness. Full quantum calculations are too costly for the long runs needed.

The ask is a simulator that grows an amorphous film from a set of plasma conditions and reports density and hydrogen content. It should reproduce measured values for materials it did not see in tuning, and it should not depend on expert hand-tuning for each recipe.

## Why it matters

Device and display engineers who make passivation and barrier layers would use it on day one. They would enter a plasma recipe, see the predicted density and hydrogen content, and decide which recipes to test in the chamber.

## The benchmark

Status: **needed**.

Reference data are measured hydrogen content and density of amorphous silicon films from published plasma deposition studies, with recipes listed. The benchmark keepers hold back a held-out set of recipes that is not released. Electronic-structure reference energies for surface reactions come from a high-accuracy method on fixed cluster models.

The harness reports the hydrogen error, the density error and the GPU wall time for a 2 nm film.

## What exists today

Reactive force fields in LAMMPS and similar codes can grow amorphous films in simulation, but they are usually fitted to one material and one set of conditions. Kinetic models of plasma chemistry exist, but they describe the gas more than the surface. No open simulator is known to me that covers both plasma conditions and surface chemistry across several film types.

## Where to start

Begin with a reactive force field for silicon and hydrogen, and grow a film at one set of deposition energies. Check density and hydrogen content against one published dataset. Add an event-based model of hydrogen loss at the surface, calibrated to a few reference reaction energies. Keep the plasma input as a short list of ion energies and fluxes, so that recipes are easy to change.

## What counts

Meeting the target needs the hydrogen error, density error and wall time together. Partial results are a film that matches one measured recipe within the limits, and a surface reaction model that agrees with reference energies for two reactions.
