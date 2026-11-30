---
id: solvent-redox-potential-semiempirical-workflow
title: High-throughput workflow for solvent oxidation and reduction potentials
short: An automated pipeline that estimates the voltages at which battery solvents break down, using fast quantum chemistry.
field: energy
tags:
- redox-potential
- electrolyte-solvent
- semiempirical
- high-throughput
- workflow
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Electrolyte chemists could check a long list of solvent candidates for stability in an afternoon, before choosing which to test.
target:
- metric: Oxidation and reduction potentials against measured or high-level reference values on 100 held-out molecules, mean absolute error
  goal: ≤ 0.3 V
- metric: Time to process 1,000 molecules, one 64-core CPU node
  goal: ≤ 12 hours
- metric: Rank agreement with reference values across the held-out set (Kendall tau)
  goal: ≥ 0.75
compute: A full run is a few thousand quantum calculations on molecules of up to about 50 atoms, which takes hours on a CPU node.
starting_points:
- name: xtb
  url: https://github.com/grimme-lab/xtb
  note: An open semi-empirical quantum chemistry code, fast enough for large screens.
- name: ASE (Atomic Simulation Environment)
  url: https://gitlab.com/ase/ase
  note: A toolkit for scripting the calculations and collecting the results.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A battery electrolyte solvent must stay stable at the voltages inside the cell. If it is oxidized at the positive electrode, or reduced at the negative one, it forms gas and products that harm the cell. Chemists need an estimate for each candidate solvent before they test it.

Quantum calculations give these voltages reasonably well, but high-accuracy methods are too costly for long lists. Fast semi-empirical methods are cheap, but they can be off by a few tenths of a volt, and the error changes from one molecular family to another.

The task is to build a workflow that takes a list of molecules, computes oxidation and reduction potentials with a fast method, corrects them against a reference set where needed, and returns a ranked list with an error estimate for each molecule.

## Why it matters

Electrolyte designers use these potentials to remove unstable solvents early. A ranked list lets them spend lab time only on the most promising candidates.

## The benchmark

Status: **needed**.

Reference values are oxidation and reduction potentials from measured or high-level quantum calculations, chosen from published work by the benchmark keepers. One hundred molecules are held out and were not used when the workflow was set up. The harness runs the workflow on the list, times it on a fixed 64-core node, and reports the error and rank agreement.

## What exists today

Semi-empirical methods give quick estimates, but their errors vary across molecule families. Density functional calculations on small molecules are more accurate, and they are used in many published screens. Open workflows that combine fast methods with error estimates for solvent screening are not yet common.

## Where to start

Choose a set of solvents with known measured potentials and run the fast method on them. Find the molecule families with large errors, and fit a simple correction for each family using a training split. Test on held-out molecules, and add a per-molecule uncertainty estimate based on how the correction varies. Package the steps so a new list can be run with one command.

## What counts

Meets the target if all three lines pass on the held-out molecules. Partial results earn credit for an error within 0.3 V on the held-out set, or for a workflow that runs the full list within the time line.
