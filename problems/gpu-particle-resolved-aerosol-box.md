---
id: gpu-particle-resolved-aerosol-box
title: A GPU model that tracks every aerosol particle
short: A fast simulator that follows each aerosol particle one by one, so other aerosol models can be checked against it.
field: climate
tags:
- aerosols
- monte carlo
- particle-resolved
- gpu
- coagulation
difficulty: 42
benchmark: needed
status: open
reviewed: false
unlocks: Aerosol models in climate codes could be tested against a particle-by-particle reference on every change.
target:
- metric: Size and composition distribution after 24 simulated hours of coagulation and condensation, against a CPU particle-resolved reference (distance between distributions)
  goal: ≤ 2 % with 10⁶ particles
- metric: Wall time for 10⁶ particles over 24 simulated hours, one H100 GPU
  goal: ≤ 30 min
- metric: Mass of each chemical species, against its initial value
  goal: Conserved to ≤ 10⁻⁸ relative
compute: Several GPU-hours per test case for the reference set. Development takes a few months for a strong team.
starting_points:
- name: PartMC
  url: https://github.com/compdyn/partmc
  note: A research particle-resolved aerosol code. Its runs can serve as the reference.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Aerosol particles are small specks in the air: dust, sulphate, soot and sea salt. They grow, merge and change their chemistry as they age. Most climate models describe them as a few averaged groups, which is quick but hides how different particles mix.

Particle-resolved models follow every particle on its own. They keep track of each particle's size and chemistry as it collides with others and takes up gases. Because they are exact in a statistical sense, they serve as a reference. But they are slow, and most work uses CPU codes only.

This problem asks for a particle-resolved aerosol simulator that runs on a graphics card. It should match a trusted CPU reference on the distribution of particles and conserve every chemical species.

## Why it matters

Aerosol scientists use particle-resolved models to test simpler models and to understand how mixing state changes aerosol effects. A fast version would let them run tests across many cases, and let model developers check each change to a simpler scheme.

## The benchmark

Status: **needed**.

The reference is a CPU particle-resolved code run on a set of standard cases with different starting size distributions, chemical mixes and gas levels. These cases are fixed before the GPU code is written. Scoring uses a hidden set of cases from the same ranges, generated after the code is frozen and run by the benchmark keepers. The harness reports the distribution distance, the conservation error and the wall time on one H100 GPU.

## What exists today

Particle-resolved Monte Carlo codes exist and are used for research, mostly on CPUs. They are accurate but expensive, so each study usually runs only a handful of cases. Public GPU versions are not well known. Simpler sectional and modal schemes are fast but lose information about how particle types mix.

## Where to start

Start from the CPU reference and check that the GPU version reproduces the same distributions for one simple case with a fixed random seed. Map the random number use carefully, since results must be statistically equivalent, not bit-identical. Use a per-particle array layout that keeps memory access regular. Split the coagulation and condensation steps and tune their time steps separately.

## What counts

Meets the target if all three lines pass on the held-out cases. Partial credit for a correct GPU run on the standard cases, or one that conserves mass and matches the reference but takes up to ten times the time goal.
