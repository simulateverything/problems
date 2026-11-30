---
id: gpu-grmhd-thin-disk-accretion
title: GPU code for magnetised accretion flow near a black hole
short: A fast simulation code that follows hot, magnetised gas falling onto a black hole, using graphics cards so that long runs fit in a working week.
field: astrophysics
tags:
- grmhd
- accretion disks
- black holes
- gpu
- plasma physics
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Groups could run many accretion models with different spins and field setups, and compare each one with X-ray and radio observations, instead of running only a few expensive cases.
target:
- metric: Growth rate of the magneto-rotational instability in a standard test, relative error versus a high-resolution reference code
  goal: ≤ 5 %
- metric: Conservation of total mass and energy in a 500-orbit run, relative drift
  goal: ≤ 10⁻⁴
- metric: Wall time for 100 orbits at 256³ cells, one H100 GPU
  goal: ≤ 24 hours
compute: A research-grade run is a few GPU-days. A full set of models with different spins and field geometries needs a small GPU cluster for a few weeks.
starting_points:
- name: KHARMA
  url: https://github.com/AFD-Illinois/kharma
  note: An open GPU code for general-relativistic magnetohydrodynamics that shows what the method needs in practice.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Around a black hole, gas heats up as it falls in, and a magnetic field that is tangled into the flow transports energy outward. Simulations of this flow need general relativity, because space and time are bent strongly near the hole. They also need magnetohydrodynamics, because the magnetic field drives the turbulence that lets matter fall inward.

These simulations are very expensive. Many groups run only a handful of cases, which limits what can be learned about how spin, field strength and disk thickness change the outcome. Porting such codes to graphics cards is hard, because the code must handle sharp shocks and a moving grid near the hole.

The problem asks for a GPU code that solves these equations accurately and conserves mass and energy over long runs. It must reproduce standard test problems and known instability growth rates, and it must run a full accretion model in a practical time on one GPU.

## Why it matters

Astrophysicists who model black holes in X-ray binaries and galactic nuclei use these simulations to predict the disk structure and the outflows. Observers use the output to interpret X-ray and radio data, so faster runs mean more models to compare.

## The benchmark

Status: **needed**.

Reference solutions come from published test problems and from high-resolution runs of established public codes. The growth rate of the magneto-rotational instability in a standard setup is compared with the reference. Conservation is checked over long runs. A held-out set of accretion models, with spins and field geometries the code was not tuned on, is kept by the benchmark keepers, and their time-averaged outputs are compared with the reference. Timing is on the stated GPU.

## What exists today

Several open codes now run on GPUs and solve the relativistic magnetohydrodynamic equations for accretion flows. They are used in research and reproduce standard tests. Their accuracy depends on resolution and the treatment of the magnetic field near the hole, and long runs with strong magnetic fields remain expensive. Most published studies still use a few cases per paper.

## Where to start

Begin from a well-tested open code and profile it on one GPU. Check the growth rate of the instability against a reference at several resolutions. Use a constrained-transport scheme for the magnetic field and check that the divergence stays small. Add a moving grid near the hole if the code does not have one. Set up a suite of standard test problems that runs on each change to the code, and publish the suite with the code.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a code that meets the accuracy line on the growth-rate test, and to a documented conservation result over a shorter run.
