---
id: gpu-phonon-boltzmann-solver-thin-films
title: GPU phonon Boltzmann solver for thin films
short: A fast solver for how heat moves through very thin silicon layers, where the simple heat-flow formulas stop working.
field: electronics
tags:
- phonon
- thermal conductivity
- boltzmann transport
- gpu
- thin films
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Chip designers could check heat flow in nanoscale features before building them, instead of relying on rough rules of thumb.
target:
- metric: Thermal conductivity of silicon films 10 to 200 nm thick, relative error vs full phonon Boltzmann reference, held-out films
  goal: ≤ 5 %
- metric: Bulk silicon thermal conductivity at 300 K, relative error vs reference
  goal: ≤ 2 %
- metric: Wall time for a ten-thickness sweep, one H100 GPU
  goal: ≤ 10 min
compute: One H100 GPU and a workstation for the phonon inputs. The main cost is generating force constants with density functional theory, which takes hours per material on a CPU cluster.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Its phonon code produces the force constants the solver needs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Heat in a chip is carried by phonons, which are quantised vibrations of the crystal lattice. In a thick block of silicon, the usual heat-flow equations work well. Once a feature is only tens of nanometres across, phonons travel further than the feature is wide, and the simple equations give the wrong answer.

The full description is the phonon Boltzmann transport equation. It tracks how many phonons of each frequency and direction exist at each point in space. Solving it accurately needs the lattice vibration properties of the material, and the solver has to resolve a very large set of frequencies and directions. Existing codes do this well for bulk crystals, but slowly.

The task is to build an open, GPU-based solver that handles thin films and small geometries. It should match full reference solutions closely and run in minutes.

## Why it matters

Thermal engineers at chip and power-device companies, and academic groups studying nanoscale heat, would use it to check how thin layers conduct heat before committing to a design. On day one they could screen many film thicknesses and materials in an afternoon, instead of waiting days per case on a CPU cluster.

## The benchmark

Status: **needed**.

Reference values come from published full phonon Boltzmann calculations for silicon films, run with the same inputs (force constants from density functional theory) for both codes. A held-out set of film thicknesses and materials, chosen after the solver is frozen, tests whether the answers hold beyond the cases used in development. Speed is measured on one H100 GPU for a fixed sweep of ten thicknesses. Each result is compared to the reference as a relative error on thermal conductivity. Hardware and inputs must be listed with every number.

## What exists today

Several open codes solve the phonon Boltzmann equation for bulk crystals with good accuracy, and they run on CPUs. Their cost grows quickly with the resolution needed for thin films, where each film thickness is a separate run. GPU ports exist for parts of the problem, but few cover the full thin-film case in a form that is easy to check. Accurate for bulk crystals, slow and hard to batch for thin films.

## Where to start

Begin with the bulk silicon case, where reference numbers are easy to find, and reproduce them on the GPU. Use the phonon data from a density functional theory code such as Quantum ESPRESSO, which can produce the vibrational inputs. Add boundary scattering at the film surfaces, then check each step against the CPU reference. Batch the frequency and direction grid so the GPU stays busy. Add gate-scale geometry only after the film results match. Keep every intermediate result, since partial credit depends on it.

## What counts

A solution meets the target if all accuracy lines hold on the held-out films and the GPU sweep finishes in time. Partial credit is given for a bulk-limit match to the reference and for a correct thin-film trend within the error limit, even if the speed target is missed.
