---
id: blob-turbulence-scrape-off-layer-gpu
title: GPU simulation of filament transport in the scrape-off layer
short: A fast fusion-edge turbulence code that tracks the blobs of hot plasma that fling heat and particles toward the walls.
field: plasma
tags:
- scrape-off layer
- filaments
- turbulence
- gpu
- edge plasma
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Wall loads from blob bursts could be predicted for a design, not inferred from a few experiments on other machines.
target:
- metric: Radial profile of time-averaged density and temperature vs BOUT++ on the reference SOL case, relative difference
  goal: ≤ 10 %
- metric: Blob (filament) size and speed distributions vs reference, held-out case, one H100 GPU for timing lines
  goal: Within 20 % in the mean
- metric: Wall time for one turbulent steady-state run, one H100 GPU
  goal: ≤ 48 h
compute: Several thousand GPU-hours for development and the reference set, plus cluster time for the reference code.
starting_points:
- name: BOUT++
  url: https://github.com/boutproject/BOUT-dev
  note: A widely used framework for edge turbulence. Provides the reference case.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In the scrape-off layer, the open field lines carry heat and particles away from the core. Turbulence in this region forms filaments, sometimes called blobs, that break away and fly outward at high speed. Each blob carries a burst of hot plasma to the vessel wall, and these bursts can set the average wall load.

Simulating this turbulence is hard. The filaments are small, the layer is thin, and the physics mixes fluid motion with the effects of the magnetic field. Fluid codes that run on clusters can do it, but each steady-state run takes a long time.

The problem asks for a GPU code for scrape-off layer turbulence that reproduces the blob statistics and the average profiles of a reference code on a shared case.

## Why it matters

Wall and divertor designers need the blob flux to the walls to plan material loads. On day one, a group could compare the predicted wall loads of several design options and see which ones the blobs threaten most.

## The benchmark

Status: **needed**.

The reference is a steady-state BOUT++ run on a published scrape-off layer case, with its time-averaged profiles and blob statistics. A second case with different parameters is generated after the code is frozen and held out. The harness compares profiles and blob statistics on both cases, and times one steady-state run on one H100 GPU.

## What exists today

BOUT++ and related fluid turbulence codes are established for scrape-off layer studies and have been compared with experiment in several cases. GPU work for these codes exists in parts. Long runs on large clusters are still needed for converged statistics, and the blob statistics are sensitive to boundary conditions that vary between codes.

## Where to start

Start with the reference case and reproduce the time-averaged profiles first. Then track the blob statistics over a long enough window, since they settle slowly. Profile the elliptic solves, which usually dominate. Test boundary condition choices one at a time against the reference. Report the averaging window and any statistic that has not converged.

## What counts

A code that meets the profile, blob-statistics and timing targets on the held-out case meets the problem. Partial credit goes to a code that matches the mean profiles on the base case, or to one that reproduces blob sizes but not blob speeds.
