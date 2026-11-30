---
id: electron-bernstein-wave-full-wave-absorption
title: Full-wave model of electron Bernstein wave heating in dense plasmas
short: A wave model for a microwave heating method that works in plasmas too dense for the usual microwaves, and shows how much of the power the core absorbs.
field: plasma
tags:
- electron bernstein waves
- full wave
- heating
- microwave
- absorption
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Heating schemes for dense plasmas could be assessed before an antenna is built, with absorption shown across the full cross-section.
target:
- metric: Absorbed power fraction and deposition location vs a reference full-wave code on the benchmark case, absolute and relative difference
  goal: ≤ 0.05 absolute, ≤ 10 % relative
- metric: Mode conversion efficiency from the launched wave, benchmark cases, relative difference
  goal: ≤ 15 %
- metric: Wall time for one full-wave solve, one H100 GPU
  goal: ≤ 5 min
compute: A few hundred GPU-hours for development. Reference solves come from a full-wave code on a workstation or cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Electron Bernstein waves are a kind of microwave that can heat very dense plasmas, which block the usual microwaves. The launched wave must first convert into a Bernstein wave at a set layer in the plasma, and then it is absorbed by the electrons. The conversion step decides how much power reaches the core.

The wave physics is full-wave, and the conversion happens in a thin layer where the wave scale is short. The calculation must resolve that layer and the absorption that follows. Ray pictures do not capture the conversion, and full-wave codes that do are slow, especially in three dimensions.

The problem asks for a full-wave model of Bernstein wave heating that shows the absorbed power and the conversion efficiency, and matches a reference full-wave code on held-out cases.

## Why it matters

Plasma heating groups need to know whether Bernstein waves can reach the core in dense plasmas, before they commit to a launcher. On day one, a team could compare launch angles and see the absorbed power in the core.

## The benchmark

Status: **needed**.

The reference is full-wave solutions from an established code for benchmark dense plasmas, with absorbed power and conversion efficiency. A held-out set of plasmas and launch angles is generated after the solver is frozen. The harness compares absorbed power, deposition location and conversion efficiency on that set, and times one full-wave solve on one H100.

## What exists today

Full-wave and mode conversion codes exist for electron Bernstein waves and have been compared in a few studies. They are slow, and the conversion efficiency is sensitive to the layer resolution. Experimental results on dense plasmas are limited, which leaves the modeling without many checks.

## Where to start

Start with a one-dimensional slab benchmark and reproduce the conversion efficiency. Then move to a toroidal geometry with a simple density profile, and check the absorbed power. Resolve the conversion layer with a local refinement, and check convergence. Test the held-out plasmas once the solver is frozen. Report the layer resolution needed for each case.

## What counts

A solver that meets the absorption, conversion and timing targets on the held-out plasmas meets the problem. Partial credit goes to a slab solver that matches the conversion efficiency, or one that matches absorption on one toroidal case only.
