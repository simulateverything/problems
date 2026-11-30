---
id: gpu-langevin-fission-yields
title: A GPU Langevin code for fission yields across many nuclei
short: A fast simulator that follows heavy nuclei as they stretch, split and release fragments, so fission yields can be computed for many nuclei at once.
field: nuclear
tags:
- fission
- langevin
- gpu
- yields
- dynamics
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could fill in fission yields for thousands of nuclei that were never measured, and feed those tables to reactor and nucleosynthesis models.
target:
- metric: Mass-yield peak positions, mean absolute error vs measured yields on a blind set of actinides (mass units)
  goal: ≤ 1.5 mass units
- metric: Total kinetic energy of fragments, mean absolute error vs measured values on the same blind set
  goal: ≤ 5 MeV
- metric: Wall time for 10⁴ trajectories for one nucleus, one H100 GPU
  goal: ≤ 2 min
- metric: 'Batch throughput: nuclei completed in 24 h for a 500-nucleus list, one H100 GPU'
  goal: ≥ 500 nuclei
compute: About 10⁴ Langevin trajectories per nucleus, each a few thousand time steps, on one GPU, for a batch of a few hundred nuclei. A precomputed deformation-energy surface per nucleus from a mean-field code is also needed, which costs hours on a CPU node per nucleus.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a heavy nucleus splits, it can divide in many ways. The mass and charge of each piece, the number of neutrons that fly off, and the energy the pieces carry all depend on the path the nucleus takes from one shape to two. Good models follow that path step by step, using equations of motion with random kicks, which is called Langevin dynamics. They average over many runs. Such runs are slow today, so most yield tables come from simpler formulas or fits to data. The ask is an open Langevin code that runs many nuclei at once on a GPU. It should produce mass and charge yields and fragment energies, and it should match the measured peaks well enough to be trusted by reactor and nucleosynthesis users. It must run from one input file for any nucleus in the benchmark set.

## Why it matters

Reactor designers need fission product yields to predict fuel behaviour and waste. Nucleosynthesis modellers need yields for nuclei that cannot be made in a lab, where no data exist. On day one, a user loads a list of a few hundred nuclei, runs the batch on a GPU node, and gets yield tables to drop into a reactor or network code.

## The benchmark

Status: **needed**.

Reference data are measured mass and charge yields and total kinetic energies from public evaluations and the EXFOR nuclear reaction database, for neutron-induced and spontaneous fission of actinides. Benchmark keepers hold back a blind set of nuclei and energies that the code author never sees. The harness scores peak position, peak width and total kinetic energy on that set. Wall time is measured for a fixed batch of 10⁴ trajectories per nucleus on one H100 GPU, using the same input files.

## What exists today

Several research codes simulate fission with Langevin equations or with statistical scission-point models. They reproduce the broad double-humped mass distribution and its main trends. Fine structure, charge yields and fragment energies are often fitted system by system, and runs over many nuclei take a long time on CPU clusters. Public evaluations are good for well-studied actinides but do not reach most of the chart.

## Where to start

Begin with a one-dimensional Langevin model in a few collective coordinates, such as elongation, neck and mass asymmetry. Use a simple potential from a published liquid-drop model with shell corrections. Get it running on the GPU for one nucleus first, then batch many nuclei with one thread block per trajectory. Check against the mass-yield peaks of three well-measured actinides before expanding. Add energy-dependent friction and temperature-dependent shell damping only once the baseline is stable. Keep the random seed in the output so that runs can be checked again.

## What counts

Meeting the target means matching all three accuracy and speed lines on the blind set and the reference GPU. Partial credit goes to a correct, reproducible GPU code that places the mass peaks within 3 mass units, and to a batch run that completes on the full list of nuclei.
