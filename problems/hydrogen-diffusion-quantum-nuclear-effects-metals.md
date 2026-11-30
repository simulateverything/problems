---
id: hydrogen-diffusion-quantum-nuclear-effects-metals
title: Hydrogen diffusion in metals with quantum nuclear effects included
short: A simulation method that includes the quantum behaviour of light hydrogen atoms, which can tunnel through energy barriers, when predicting how fast hydrogen moves in a metal.
field: materials
tags:
- hydrogen
- quantum-nuclear-effects
- tunnelling
- metals
- diffusion
difficulty: 84
benchmark: needed
status: open
reviewed: false
unlocks: Hydrogen embrittlement and storage in metals could be predicted at low temperature, where classical simulations are known to fail.
target:
- metric: Hydrogen diffusion coefficient in a bcc metal from 150 K to 400 K, against measured permeation or tracer data, within a factor
  goal: within a factor of 3 over the range
- metric: Mean relative error in hop rates against high-accuracy path-integral reference values for 10 hops
  goal: ≤ 20 %
- metric: Wall time for the diffusion coefficient at one temperature, one H100 GPU with a machine-learned potential
  goal: ≤ 96 h
compute: Path-integral or quantum-correction sampling with many replicas, each with a machine-learned potential, plus DFT training data. Several GPU-days per temperature.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Runs the classical molecular dynamics that the quantum corrections start from.
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Provides DFT data for training the potential for the hydrogen-metal system.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Hydrogen is so light that its quantum nature matters at room temperature. It can tunnel through an energy barrier instead of climbing over it, and its zero-point vibrations change the barrier height. A classical simulation treats the atom as a point, and so can badly over- or underestimate its hop rate. Quantum methods exist, but they are costly and hard to combine with machine-learned potentials.

This problem asks for a method that predicts the diffusion of hydrogen in a bcc metal across a range of low temperatures, including quantum nuclear effects, using a machine-learned potential. The predictions should match measured hydrogen diffusion within a factor over the whole range, and reproduce reference quantum hop rates for a set of hops.

The difficulty is combining the quantum sampling with an accurate potential, while keeping the cost within reach of a single GPU.

## Why it matters

Engineers designing hydrogen storage or assessing hydrogen embrittlement of steels need diffusion at service temperature, where tunnelling and zero-point effects matter. On day one they would compute the hydrogen diffusion for a candidate metal and use it to judge the risk.

## The benchmark

Status: **needed**.

Measured hydrogen permeation or tracer diffusion for one bcc metal from the literature is the external reference over 150 K to 400 K. Quantum hop rates for 10 hops come from published path-integral calculations, with fixed settings. A held-out set of two further metals is kept by the benchmark keepers and revealed after the method is frozen. Reference hardware is one H100 GPU.

## What exists today

Path-integral and quantum-correction methods have been applied to hydrogen in a few metals, and some studies compare them with measurements. These calculations are costly and often rely on hand-built potentials. A benchmarked method that uses machine-learned potentials across several metals is not yet established.

## Where to start

Begin with one hop of hydrogen in a bcc metal and compute its rate with a classical transition-state estimate. Add the zero-point correction, then a path-integral method for the same hop, and compare with published quantum values. Extend to the full temperature range and to the diffusion coefficient. Keep a record of how each quantum correction changes the answer.

## What counts

A solution meets the target if the held-out diffusion goal and the hop-rate accuracy hold within the time limit. Partial credit goes to a method that reproduces the quantum hop rates for one metal and gives a diffusion coefficient within a factor of 3 at one temperature.
