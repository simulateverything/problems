---
id: gpu-kinetic-monte-carlo-film-growth
title: A GPU simulator for atom-by-atom thin film growth
short: A fast computer model that shows how a solid film builds up one atom at a time when it is deposited onto a surface.
field: materials
tags:
- thin-films
- kinetic-monte-carlo
- deposition
- gpu
- growth
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Process engineers could test a deposition recipe on a computer and see the likely film structure the same day, before using a coating chamber.
target:
- metric: Mean surface roughness after 1 to 10 monolayers, against a trusted CPU kinetic Monte Carlo code run on the same rate table
  goal: Agreement within 5 %
- metric: Wall time for a 1000 × 1000 site lattice grown to 100 monolayers, one H100 GPU
  goal: ≤ 2 hours
- metric: Growth-mode transition temperature (layer-by-layer to island growth) against published kinetic models for a simple metal
  goal: Within 20 % of the model value
compute: One GPU workstation. Each run is a few hours of lattice events, and a parameter map needs many runs. The code itself is the main work.
starting_points:
- name: SPPARKS
  url: https://github.com/spparks/spparks
  note: A kinetic Monte Carlo code that already supports lattice growth models and is a good reference for event-by-event checks.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A thin film is a layer of material only tens to thousands of atoms thick, grown by sputtering, evaporation or epitaxy. Its quality depends on how atoms land, move and attach to the surface. Today, most film recipes are found by trial and error, because the atomic process runs too fast to watch and too slowly to simulate for long with the most detailed tools.

A kinetic Monte Carlo model is the usual middle route. It treats growth as a list of atomic hops and attachments, each with a rate, and advances time by the events that happen. The hard part is that realistic rate tables are large, the lattice is big, and the code must run for many monolayers. CPU codes take days for runs that engineers want in hours.

The ask is a GPU version that reproduces the growth of a simple metal film, such as copper, event for event on small lattices, and matches measured growth modes on larger ones. It should read its rates from a file so that new materials can be added without changing the code.

## Why it matters

Coating and electronics engineers would use it on day one. They would choose a deposition temperature or deposition rate, run the simulator on a few settings, and rank them by roughness and island density before printing a test batch of wafers.

## The benchmark

Status: **needed**.

Reference data come from two sources. The first is published in situ growth measurements of simple metal films, such as intensity oscillations in reflection high-energy electron diffraction. The second is established kinetic models for submonolayer island growth, which give closed-form scaling laws. The benchmark keepers hold back a held-out set of growth conditions that is not released to developers.

The harness reports roughness, island density and growth mode for each condition, and times the run on one reference GPU. A trusted CPU kinetic Monte Carlo code run on the same rate table gives the event-by-event reference.

## What exists today

Kinetic Monte Carlo codes such as SPPARKS run on CPUs and handle simple lattice growth models well. Molecular dynamics codes such as LAMMPS can deposit atoms one at a time, but they reach only very short times and small films. The gap is a GPU lattice code that takes realistic rate tables for many materials and is checked against in situ growth data across several growth modes, not one.

## Where to start

Begin with a rate-table lattice model for an fcc metal such as copper. Port the event loop to the GPU with parallel updates over independent regions, and check the port against the CPU code event for event on small lattices. Add diffusion barriers from published work and compare growth modes with one in situ dataset. Keep rates in an input file so that others can swap in new materials. Use the scaling laws from the kinetic models as a quick test before the full benchmark.

## What counts

Meeting the target needs all three lines together: the speed test, the roughness agreement and the growth-mode transition. Partial results that earn credit are a verified GPU port that matches the CPU code event for event, and an in situ comparison for one growth mode.
