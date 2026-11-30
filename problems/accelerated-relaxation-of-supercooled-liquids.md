---
id: accelerated-relaxation-of-supercooled-liquids
title: Accelerated simulation of glass-forming liquid relaxation times
short: A method that speeds up a molecular simulation of a cooling liquid so that its slow relaxation time can be reached, instead of running for impossibly long.
field: materials
tags:
- glass-transition
- supercooled-liquid
- accelerated-md
- relaxation
- molecular-dynamics
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Glass scientists could predict how fast a glass will slow down near its glass transition, which controls how it can be processed and how stable it is over time.
target:
- metric: Structural relaxation time at a set of temperatures, against long reference simulations on the same small system
  goal: Agreement within a factor of 2 over the range where the reference is available
- metric: Relaxation time at a temperature 30 % below the reference range, extrapolated from accelerated runs, against the reference where it can be checked
  goal: Agreement within a factor of 5
- metric: Wall time to reach a relaxation time one decade beyond the plain molecular dynamics limit, one H100 GPU
  goal: ≤ 48 hours
compute: A GPU for each composition and temperature. The accelerated runs are many short simulations, so they scale well across GPUs.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: A molecular dynamics code used for the reference runs and as a base for the accelerated method.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

As a glass-forming liquid is cooled, it becomes thicker, and the time for its structure to rearrange grows very fast. Near the glass transition the rearrangement time can reach many orders of magnitude beyond what a simple molecular simulation can cover. The temperature at which the liquid stops flowing, and the stability of the glass below it, depend on that time.

Accelerated methods can help by biasing the simulation over energy barriers, or by using many short runs to build the statistics of rare moves. Each method needs checks, since a bias can change the dynamics it is meant to describe.

The ask is an accelerated simulation method for the relaxation time of a glass-forming liquid. It must match long reference runs on small systems where those are possible, and it must reach a relaxation time one decade beyond the plain simulation limit on one GPU.

## Why it matters

Glass scientists and process engineers who need to know how stable a glass will be over time would use it on day one. They would set a composition and a temperature, read the relaxation time, and decide whether the glass will hold its structure at the use temperature.

## The benchmark

Status: **needed**.

Reference data are relaxation times from long molecular dynamics runs on small systems, which are fully sampled in the range they can reach, and measured viscosity data from published studies of the same glass where available. The benchmark keepers hold back a held-out composition that is not released. The harness reports the agreement with the reference, the extrapolation error on the held-out composition, and the wall time on one H100 GPU.

## What exists today

Molecular dynamics codes such as LAMMPS reach relaxation times only a few orders of magnitude beyond the glass transition. Accelerated methods such as transition path sampling and bias schemes are used for simpler liquids, and a few glass studies use them for small systems. Few studies test the method on a held-out composition against reference runs and measured viscosity.

## Where to start

Run long reference simulations of a small supercooled liquid, and record the relaxation times in the range they cover. Test one accelerated method on the same system, and check agreement where the reference exists. Then move the temperature down and report the error in the extrapolated range. Apply the method to a held-out composition, and compare with measured viscosity.

## What counts

Meeting the target needs the agreement with the reference, the extrapolation error and the wall time together. Partial results are an accelerated run that matches the reference relaxation time on one small system, and a run that reaches one decade beyond the plain limit.
