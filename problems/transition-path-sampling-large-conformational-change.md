---
id: transition-path-sampling-large-conformational-change
title: Sampling the pathways of a large protein shape change on GPUs
short: A method that collects many complete pathways between two shapes of a protein, so that the route and the barriers can be read from the data.
field: biology
tags:
- transition path sampling
- conformational change
- pathways
- gpu
- molecular dynamics
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Shape changes of proteins that drive function could be mapped as routes with their barriers, which tells a designer where to intervene.
target:
- metric: Fraction of sampled transition paths that connect the two held-out end states within 2 Å RMSD, 10 held-out proteins
  goal: ≥ 0.3 of trial paths
- metric: Barrier height along the best path vs a reference free energy profile, same proteins
  goal: error ≤ 1.5 kcal/mol
- metric: Wall time to collect 1,000 transition paths for one protein, one H100 GPU per path, 64 GPUs
  goal: ≤ 7 days
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few thousand GPU-days per protein for a full set of paths.
starting_points:
- name: OpenPathSampling
  url: https://github.com/OpenPathSampling/openpathsampling
  note: A framework for path sampling that can be extended to GPU engines.
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: GPU molecular dynamics used to run the trial paths.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Some proteins change shape in ways that take a long time to see, even with good methods. Transition path sampling collects many complete pathways between two known shapes, and it does not need to guess the route in advance. The route and the barriers can then be read from the paths.

The method is costly. Each path is a long trajectory, and most trial moves fail. Choosing the end states and the shooting moves well makes a large difference, and the free energy from paths must be checked against an independent reference.

The task is to build an open GPU path sampler that collects many transition paths between two held-out end states, and that recovers the barrier height on held-out proteins within the stated error.

## Why it matters

Biophysicists and drug designers who want the route of a shape change, such as a transporter switching between inward and outward states. They use it on day one to find the bottleneck state where a drug might act.

## The benchmark

Status: **needed**.

Use proteins with two experimental end states and a reference free energy profile from a slow method, and hold out ten proteins not used in development. Count the trial paths that connect the end states, and compare the barrier from the paths with the reference. Time 1,000 paths on 64 H100 GPUs, and report the GPU-days per protein.

## What exists today

Transition path sampling and related methods have been used for protein conformational changes, and they give pathways without a guessed route. Their cost is high, and results for large proteins are often limited to a few systems. Open GPU-ready tools with reported acceptance rates and barrier checks on held-out proteins are fewer.

## Where to start

Start with a small protein with a short transition, and check the shooting moves and the acceptance rates. Scale to larger proteins once the method reproduces the reference barrier on the small ones. Report acceptance rates and barrier errors per protein, not only the success cases. Keep the end-state definitions fixed before the test.

## What counts

Meeting all targets earns full credit. Partial credit goes to a sampler that meets the barrier target on held-out proteins with short transitions, even if the path count target is missed.
