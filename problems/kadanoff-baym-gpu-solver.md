---
id: kadanoff-baym-gpu-solver
title: A GPU Kadanoff-Baym solver for weakly correlated electrons
short: A fast GPU code that follows electrons in real time after a sudden change, using a well-known set of equations.
field: quantum-matter
tags:
- kadanoff-baym
- nonequilibrium green's function
- gpu
- quench
- real time
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Scientists could run quench studies of many model metals on one GPU, and screen them before committing to a larger calculation.
target:
- metric: Occupation and energy after a quench, vs an existing reference code, Hubbard-type model with 2D lattice, max deviation
  goal: ≤ 0.5 % over the full run
- metric: Wall time for a 10-unit-time run on a 32 × 32 lattice, one H100 GPU
  goal: ≤ 15 min
- metric: Energy conservation drift over the run, same model, one H100 GPU
  goal: ≤ 10⁻⁴ relative
compute: Many time steps on a dense two-time correlation function. A single GPU is enough for mid-sized lattices, and the reference runs need a CPU cluster or a long serial run.
starting_points:
- name: TRIQS
  url: https://triqs.github.io/
  note: Open many-body toolkit with tools for Green's functions and real-time work.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

After a sudden change, such as a quench or a short laser pulse, electrons in a solid move out of balance. Kadanoff-Baym equations describe that motion. They are the standard starting point for real-time many-body work when the interaction is weak to moderate, and they track the full memory of past events.

The equations are well known, but solving them is costly. Each time step needs integrals over past times, and the cost grows fast with the number of time steps and lattice sites. A carefully written GPU code can make these runs practical for lattices large enough to show real physics.

The task is a GPU code that solves the second-order Kadanoff-Baym equations for a lattice model after a quench. It must conserve energy and particle number to a tight tolerance, and must agree with a trusted reference code on the same inputs.

## Why it matters

Theorists who study how a solid relaxes after light excites it need these runs to find out which processes drive the relaxation. A fast code lets them scan interaction strength and quench size, and compare the results against measured transient signals.

## The benchmark

Status: **needed**.

Reference data come from an existing, well-tested CPU Kadanoff-Baym code run on the same lattice model and quench, with the outputs compared at fixed times. The benchmark uses quench parameters that are fixed after the GPU code is frozen, and a few lattice sizes kept back from the public tests. The harness reports the occupation and energy deviations, the energy drift, and the wall time on one reference GPU.

## What exists today

Several CPU codes solve second-order Kadanoff-Baym equations for lattice models and are trusted in the field. They are slow for large lattices and long times, and most are not written to run on GPUs. Accuracy for strong interactions is limited by the approximation, not by the solver.

## Where to start

- Pick a small one-band lattice model and a reference CPU run, and write a plain GPU version of the time stepping.
- Check energy and particle number at every step before adding any optimisation.
- Speed up the memory-heavy integrals over past times with blocking and batched operations.
- Test on a larger lattice against the reference, and on a second model family.

## What counts

Meeting the agreement and speed targets together earns full credit. A correct GPU code on a small lattice, with conservation checks passing, earns partial credit.
