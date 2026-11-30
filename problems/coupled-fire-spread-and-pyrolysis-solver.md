---
id: coupled-fire-spread-and-pyrolysis-solver
title: Open fire spread solver that couples flame, heat and fuel burn-off
short: A tool that predicts how a fire spreads across a building or a fuel bed, with the heat from the flames driving the spread.
field: fluids
tags:
- fire
- pyrolysis
- wildfire
- heat-transfer
- combustion
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: Fire engineers and land managers could test evacuation routes, sprinkler layouts and firebreak plans against spread predictions before a real fire happens.
target:
- metric: Peak heat release rate error vs cone calorimeter measurements, held-out materials
  goal: ≤ 15%
- metric: Rate of spread error vs published fire spread experiments, held-out fuel beds
  goal: ≤ 25% mean
- metric: Wall time for a 10-minute fire in a 200 m² compartment, one H100 GPU
  goal: ≤ 1 h
compute: Model development on a modest cluster. Validation uses published lab-scale and field-scale measurements.
starting_points:
- name: Fire Dynamics Simulator (FDS)
  url: https://github.com/firemodels/fds
  note: Widely used open fire model with flame, radiation and solid heating, a source of validation cases.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A fire spreads because the heat from the flames dries and heats the fuel ahead, and fuel gases then catch fire. Predicting this needs several processes at once: the flow of hot gas, radiation from flames, heating of solid fuel, and the chemistry by which solids break down into burnable gas. Building fire codes and wildland models handle these with simplified rules or with large, slow simulations.

The problem asks for an open solver that couples flame, heat transfer and pyrolysis in one framework, fast enough to run design what-ifs. It must match measured heat release and spread rates on materials and fuel beds it was not tuned on.

## Why it matters

Fire safety engineers, building designers and wildland fire managers. On day one they would test a building layout or a firebreak plan against likely spread and smoke, and pick the option that gives the most time for people to leave or for crews to act.

## The benchmark

Status: **needed**.

Reference data come from cone calorimeter measurements of heat release on common building materials, and from published wildland fire spread experiments. Held-out part: materials and fuel beds not used for fitting, chosen and frozen before the harness runs. Reference hardware is one H100 GPU for the compartment case. The harness reports peak heat release error, rate of spread error on held-out fuel beds and wall time.

## What exists today

Open field fire models, such as the NIST Fire Dynamics Simulator, already couple flame, radiation and solid heating for building fires and are used in practice. Wildland spread models rely on simpler empirical rules that work for standard fuels. Few open tools handle both at a practical cost, and tight coupling of pyrolysis to the gas flow remains expensive and sensitive to material property inputs.

## Where to start

Start with the cone calorimeter case: model a flat sample under a fixed heat flux, with a one-step pyrolysis reaction. Match the measured heat release rate, then tune material properties against published data. Add a simple gas burning model above the surface and check the flame height. Move to a small compartment with a fuel source and compare with published compartment tests. Only then attempt a fuel bed spread case, using a published spread experiment as the reference.

## What counts

Meeting the held-out targets on heat release and spread earns full credit. A solver that reproduces cone calorimeter heat release within the peak target on held-out materials earns partial credit.
