---
id: batched-gpu-nudged-elastic-band-solver
title: A batched GPU solver for many migration barriers at once
short: A fast engine that computes hundreds of atomic hop energy barriers in parallel on one graphics card, so barrier tables take hours instead of weeks.
field: materials
tags:
- nudged-elastic-band
- gpu
- migration-barriers
- performance
- diffusion
difficulty: 26
benchmark: needed
status: open
reviewed: false
unlocks: Barrier tables for diffusion studies could be computed for every symmetry-distinct hop in a crystal in one run, which makes large kinetic models practical.
target:
- metric: Migration barrier difference from a standard CPU nudged elastic band implementation, same energy model, 200 hops across 20 crystals, maximum absolute
  goal: ≤ 0.01 eV
- metric: Wall time for 200 barriers in 20 crystals of up to 100 atoms each, one H100 GPU, machine-learned energy model
  goal: ≤ 30 min
- metric: Mean absolute error against DFT nudged elastic band barriers for 30 hops, same settings
  goal: ≤ 0.05 eV
compute: GPU time of tens of minutes per barrier table with a machine-learned energy model. DFT reference paths add a few hundred CPU-hours if used.
starting_points:
- name: ASE
  url: https://wiki.fysik.dtu.dk/ase/
  note: Includes a standard nudged elastic band implementation to match against.
- name: MACE
  url: https://github.com/ACEsuit/mace
  note: A machine-learned energy model whose forces can drive the batched path relaxations.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A nudged elastic band calculation finds the energy along one atomic hop by relaxing a chain of intermediate images. Each barrier takes many force evaluations, and a diffusion study can need hundreds of barriers. Most codes compute them one at a time on a processor, so the setup for a full barrier table is slow even when each force evaluation is fast.

This problem asks for an engine that relaxes many nudged elastic band chains at once on a graphics card, using the same energy model as a standard implementation. It should return the same barriers, to a tight tolerance, and run a full table of hops for a set of crystals in a short time.

The difficulty is that the chains converge at different rates. A batched solver has to keep the fast ones from waiting for the slow ones, while keeping each chain stable.

## Why it matters

Groups building kinetic models for battery or alloy diffusion need barrier tables with hundreds of entries. On day one they would compute a full table for a new crystal and feed it into a kinetic Monte Carlo study.

## The benchmark

Status: **needed**.

The reference is a standard CPU nudged elastic band implementation with the same energy model, run on 200 hops in 20 crystals with fixed settings. DFT reference paths for 30 hops are taken from published calculations. A held-out set of crystals is kept by the benchmark keepers and revealed after the solver is frozen. Timing is measured on one H100 GPU.

## What exists today

Nudged elastic band is implemented in several simulation codes, and most run one path at a time or parallelise over images. Batched GPU versions are not common in open tools, and their agreement with CPU references is not always documented. A verified, batched solver with a held-out comparison is not yet a standard tool.

## Where to start

Start from the nudged elastic band routine in ASE, and reproduce its barrier for one hop on the CPU. Port the force evaluation to a batched form, so that many images are evaluated in one call. Add a convergence check per chain, and keep converged chains out of the batch. Compare barriers on 200 hops against the CPU reference, then time the full table.

## What counts

A solution meets the target if the match to the CPU reference, the timing and the DFT accuracy goals all hold on the held-out crystals. Partial credit goes to a solver that matches the CPU barriers within 0.01 eV for crystals of up to 50 atoms.
