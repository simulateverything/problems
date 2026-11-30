---
id: gpu-three-dimensional-dendrite-solidification
title: GPU model of three-dimensional dendrite growth in alloys
short: A fast graphics-card model that grows the branched crystal arms that form when an alloy solidifies from the melt.
field: materials
tags:
- phase-field
- solidification
- dendrites
- gpu
- alloys
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Casting engineers could predict the arm spacing and the segregation pattern of a casting before the mould is built.
target:
- metric: Tip velocity and tip radius of a single dendrite, against the analytic solvability theory in two dimensions
  goal: Error ≤ 5 %
- metric: Primary arm spacing in a 3D run, against measured spacing for one published casting alloy
  goal: Within 15 %
- metric: Wall time for a 1 mm³ run with 10⁸ cells, one H100 GPU
  goal: ≤ 24 hours
compute: A GPU for each run. Three-dimensional runs need 10⁸ cells or more, so memory and communication between GPUs decide the speed.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When an alloy solidifies, crystal arms called dendrites grow into the liquid. Their spacing and the pattern of solute left between them set the strength, the porosity and the cracking risk of castings and welds. Phase-field models can follow the arms as they grow, and they can show how the pattern changes with cooling speed.

Full three-dimensional runs are expensive. A fine grid is needed near the tips, and the simulation must cover a region large enough to show many arms. Two-dimensional results are fast, but they do not always match the shape of real arms.

The ask is a GPU three-dimensional phase-field model of dendrite growth, which reproduces the known tip behaviour in two dimensions, and whose arm spacing matches a published casting experiment in three dimensions.

## Why it matters

Foundry and casting engineers would use it on day one. They would enter a cooling rate and an alloy, and read the likely arm spacing and the segregation pattern, to decide the mould design or the cooling plan.

## The benchmark

Status: **needed**.

Reference data are the analytic solvability theory for a single two-dimensional dendrite tip, and measured arm spacings from published casting studies of one alloy. The benchmark keepers hold back a held-out casting study, with its cooling conditions, that is not released. The harness reports the tip error, the spacing error on the held-out study, and the wall time on one H100 GPU.

## What exists today

Phase-field frameworks such as PRISMS-PF and MOOSE can model dendrites in two and three dimensions on CPU clusters. Analytic solvability theory describes single tips well, but it does not give the full pattern. Full three-dimensional runs on a single GPU are rare in open codes, and few are checked against measured arm spacing.

## Where to start

Start with a two-dimensional dendrite and check the tip velocity and radius against the solvability theory. Port the solver to the GPU, and check against the CPU code on a small three-dimensional run. Add a moving frame so that the simulation follows the growing tips. Fit the anisotropy to one published alloy, and compare the arm spacing with a held-out casting study.

## What counts

Meeting the target needs the tip agreement, the arm spacing agreement and the wall time together. Partial results are a two-dimensional tip that matches the theory, and a verified three-dimensional GPU run that matches the CPU code on a small domain.
