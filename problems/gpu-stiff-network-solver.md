---
id: gpu-stiff-network-solver
title: A GPU solver for stiff nucleosynthesis networks
short: A fast numerical engine that evolves the abundances of hundreds of isotopes through time, running many stellar trajectories at once on a GPU.
field: nuclear
tags:
- nucleosynthesis
- reaction-network
- gpu
- stiff-solver
- ode
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Simulation groups could run full nucleosynthesis for every tracer particle in a supernova or merger model, instead of a small sample, and test many rate sets in one batch.
target:
- metric: Final abundances vs SkyNet or XNet on 50 fresh reference trajectories, all isotopes above 10⁻¹⁰ mass fraction, maximum relative error
  goal: ≤ 1 %
- metric: Mass conservation error over a full trajectory, same 50 trajectories
  goal: ≤ 10⁻⁸ relative
- metric: Wall time for 10⁴ tracer trajectories of a 150-isotope network, one H100 GPU
  goal: ≤ 10 min
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: A batch of 10⁴ time-dependent trajectories, each with a network of a few hundred isotopes and tens of thousands of time steps, on one GPU. Rate tables are read from memory.
starting_points:
- name: SkyNet
  url: https://github.com/jlippuner/skynet
  note: An open nuclear reaction network code used for astrophysical nucleosynthesis, a reference for accuracy.
- name: XNet
  url: https://github.com/starkiller-astro/XNet
  note: An open reaction network code, a second reference for accuracy checks.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A nucleosynthesis network tracks how many atoms of each isotope exist, and how that changes as nuclear reactions convert one isotope into another. The equations are stiff. Some reactions take microseconds and others take hours, so a solver must take very small steps when fast reactions are active. Open codes do this well on a single core, but a supernova or neutron star merger model may need thousands of trajectories, one for each piece of ejected matter. The ask is an open network solver that runs a full batch of trajectories on a GPU. It must reproduce the abundances of established codes, keep the total mass fixed, and cut the cost per trajectory by a large factor.

## Why it matters

Astrophysicists use these networks to predict which elements a stellar explosion makes. On day one, a modeller runs a batch of ejecta trajectories from a merger simulation and gets the isotope pattern for each piece of ejected matter.

## The benchmark

Status: **needed**.

Reference abundances come from two established open network codes on fresh trajectories generated after the solver is frozen, covering a range of temperatures, densities and electron fractions. The harness compares final abundances for all isotopes above a fixed threshold, and checks mass conservation along each trajectory. It times 10⁴ trajectories on one H100 GPU with the same network and rate files.

## What exists today

Open reaction network codes such as SkyNet and XNet are the baseline. They are accurate and well tested on CPUs, and many groups use them. Running large batches of trajectories for three-dimensional models remains expensive, and GPU ports of network solvers are still uncommon.

## Where to start

Start from an existing open network, copy its rate tables and reaction list, and write the same stiff solver in CUDA or a portable GPU language. Use one thread block per trajectory, and keep the Jacobian sparse. Test each solver step against the reference code on ten trajectories. Then run the blind set of trajectories with the frozen code. Record the time per step as well as the final error, since the speed line needs both.

## What counts

Meeting the target means passing all four lines on the blind set. Partial credit goes to a GPU solver that matches the reference abundances within 5 % and conserves mass, even if the speed line is missed.
