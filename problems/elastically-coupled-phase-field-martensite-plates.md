---
id: elastically-coupled-phase-field-martensite-plates
title: Elastically coupled phase-field model of martensite plates
short: A computer model of the sharp, plate-shaped crystal changes that form in steel when it is quenched, including the strain they cause in the surrounding metal.
field: materials
tags:
- phase-field
- martensite
- elasticity
- phase-transformation
- steel
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Heat-treatment and component designers could predict the shape and size of the martensite plates in a quenched part, and the distortion that comes with them.
target:
- metric: Plate shape and orientation against measured plate geometry in one published steel, using held-out cooling conditions
  goal: Within 10 % in length and width
- metric: Transformation strain energy against the analytic elastic solution for a single inclusion
  goal: Error ≤ 2 %
- metric: Wall time for a 10 µm domain with 10⁷ cells, one H100 GPU
  goal: ≤ 12 hours
compute: A GPU for each run. Elastic coupling needs a global solve at each step, so runs are slower than the grain-growth models that use only local updates.
starting_points:
- name: MOOSE
  url: https://github.com/idaholab/moose
  note: A phase-field and solid mechanics framework that couples elasticity to phase changes, and a good base for the coupled solver.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When steel is quenched, its crystal structure changes suddenly, and the new phase forms thin plates called martensite. Each plate changes shape and volume, and the strain must be absorbed by the surrounding metal. The plates' size, their arrangement and their distortion together set the hardness and the warping of the part.

Phase-field models can grow such plates, but the elastic coupling makes them hard to solve. Each step needs a global solution for the strain in the whole domain, and the grid must resolve thin plates. Current runs are small, and they often rely on simplified elastic constants.

The ask is a GPU phase-field model with full elastic coupling for martensite plates. It must reproduce the strain of a single inclusion from elasticity theory, and it must match the plate shapes of a published steel on cooling conditions held back from the fit.

## Why it matters

Heat-treatment engineers and designers of quenched components would use it on day one. They would enter a steel and a cooling profile, see the plate pattern and the expected distortion, and decide whether the part needs a change in shape or process.

## The benchmark

Status: **needed**.

Reference data are the analytic elastic solution for a single transformed inclusion, and measured plate geometries from published studies of one steel. The benchmark keepers hold back a held-out set of cooling conditions that is not released. The harness reports the plate geometry error on held-out conditions, the strain energy error, and the wall time on one H100 GPU.

## What exists today

Phase-field models with elastic coupling exist in MOOSE and in several research codes, and they reproduce single-plate results. Larger simulations of many plates are rare and slow, and most are run on CPU clusters. Few are checked against measured plate geometry under held-out cooling conditions, and GPU versions of the full coupled solve are not common in open tools.

## Where to start

Begin with a single transformed inclusion in an elastic matrix, and check the strain energy against the analytic solution. Add the plate growth with a simple driving force, and compare the shape with a published single-plate case. Port the elastic solve to the GPU, using a multigrid or preconditioned solver. Fit the driving force to one steel, and hold back a second cooling profile to test.

## What counts

Meeting the target needs the plate geometry, the strain energy and the wall time together. Partial results are a verified single-inclusion strain energy, and a plate shape that matches one published case within the limit.
