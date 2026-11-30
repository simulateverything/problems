---
id: gpu-method-of-characteristics-solver
title: A GPU method of characteristics solver for reactor neutron transport
short: A fast deterministic neutron transport solver that follows neutron paths through a reactor core, running on a graphics card.
field: nuclear
tags:
- neutronics
- method-of-characteristics
- deterministic
- gpu
- transport
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Core designers could run detailed three-dimensional transport sweeps quickly, with no statistical noise, for fast checks during design.
target:
- metric: Multiplication factor vs a reference Monte Carlo run on 15 fresh assembly and core models, mean absolute error (pcm)
  goal: ≤ 50 pcm
- metric: Pin-wise fission rate vs the reference on the same models, mean relative error
  goal: ≤ 1 %
- metric: Wall time for one three-dimensional eigenvalue solve of a full core model, one H100 GPU
  goal: ≤ 30 min
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: Ray tracing through the geometry for many angles and energy groups, followed by iterative source sweeps. Tens of minutes on one GPU.
starting_points:
- name: OpenMOC
  url: https://github.com/mit-crpg/OpenMOC
  note: An open method of characteristics neutron transport code, a reference for the method and its checks.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Reactor cores can be simulated with deterministic transport, where the neutron flux is solved on a grid of angles and energies rather than tracked one neutron at a time. The method of characteristics follows neutrons along straight rays across the geometry, and it gives smooth results without statistical noise. Its cost is in tracing the rays and sweeping the source. Open codes exist for two and three dimensions, but solves for full cores are still long on a CPU. The ask is an open GPU solver that runs three-dimensional core models, matches reference Monte Carlo results on fresh models, and produces pin-level fission rates with a documented accuracy.

## Why it matters

Core designers use fast deterministic solves for layout studies and for checking Monte Carlo runs. On day one, a designer runs the solver on a core model and compares the pin powers with the design limits.

## The benchmark

Status: **needed**.

Reference values come from reference Monte Carlo runs on fifteen assembly and core models, generated after the solver is frozen. Benchmark keepers hold back a blind set of these models, and the author does not see their reference results. The harness compares the multiplication factor and pin-wise fission rates, and times one full-core solve on one H100 GPU.

## What exists today

The method of characteristics is implemented in open codes such as OpenMOC, and in several commercial and laboratory codes. GPU versions exist in research form. Their accuracy is good for well-tested geometries, but full three-dimensional core solves are slow on a single device.

## Where to start

Port the ray tracing and the source iteration of a standard two-dimensional solver to the GPU. Check the multiplication factor on a single assembly against a reference. Extend to three dimensions with axial meshing. Then run the fresh core models, and record the timing of each sweep so that any slowdown can be traced.

## What counts

Meeting the target means passing all four lines on the blind models. Partial credit goes to a GPU solver that reproduces the reference multiplication factor within 100 pcm for a two-dimensional core.
