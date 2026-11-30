---
id: spin-aware-mlip-magnetic-alloys
title: Machine-learned potentials that include magnetic spin
short: A potential for magnetic metals such as iron, cobalt and nickel that tracks each atom's magnetic moment as well as its position.
field: materials
tags:
- spin
- magnetism
- machine-learned-potentials
- iron
- alloys
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Magnetic steels and magnets could be simulated at high temperature, where magnetism and atomic motion affect each other, instead of treating magnetism as frozen.
target:
- metric: Mean absolute energy error against spin-polarised DFT, blind set of 500 Fe-Co-Ni structures with magnetic moments
  goal: ≤ 10 meV per atom
- metric: Curie temperature of bcc iron from spin-lattice molecular dynamics, against the measured value
  goal: within 50 K
- metric: Thermal expansion of bcc iron from 300 K to 1000 K, against measured values
  goal: ≤ 2 % error at 1000 K
- metric: Wall time for a 10⁵-atom spin-lattice run for 10⁶ steps, one H100 GPU
  goal: ≤ 48 h
compute: 'Spin-polarised DFT is costly: each structure can take many CPU-hours, so several thousand reference calculations are needed. Training and molecular dynamics need one GPU.'
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Open DFT code with spin-polarised calculations for generating reference data.
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Includes spin-dynamics features in some builds, useful for coupled spin and lattice runs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Iron, cobalt and nickel get their magnetism from electron spins. At high temperature, the size of each atom's magnetic moment changes, which affects how the lattice expands and when the metal stops being magnetic. That temperature, the Curie temperature, is where a magnet loses its magnetism. Most machine-learned potentials ignore spin, so they cannot describe these effects. The ones that include spin are often slow or built for a single element.

This problem asks for a machine-learned potential that takes both atomic positions and local magnetic moments as inputs. It should be trained on spin-polarised quantum data for iron, cobalt and nickel and their alloys, and reproduce the Curie temperature of iron, its thermal expansion, and the energies of structures with different magnetic arrangements.

The challenge is that the magnetic signal is subtle and the reference calculations are hard to converge. A model fitted to them can look accurate and still give the wrong magnetism at high temperature.

## Why it matters

Researchers designing steels and magnetic alloys need to know how magnetism and lattice motion interact at service temperatures. On day one they would use the potential to map magnetic transition temperatures across a set of alloy compositions.

## The benchmark

Status: **needed**.

Reference energies and forces come from spin-polarised DFT with fixed settings, for bcc iron, cobalt and nickel structures with several magnetic arrangements, and from molecular dynamics at high temperature. The measured Curie temperature of iron and measured thermal expansion are external checks. The blind set of 500 Fe-Co-Ni structures is generated after the code is frozen and labelled by the benchmark keepers. Reference hardware is one H100 GPU for the potential and CPU nodes for DFT.

## What exists today

Spin-lattice models exist, including spin-dependent potentials and combined spin-dynamics codes, and some have reproduced the Curie temperature of iron. Most were built for one element or a fixed composition, and many are slow for large systems. A machine-learned potential that handles spin across the Fe-Co-Ni family and is tested on high-temperature properties is still an open target.

## Where to start

Begin with bcc iron alone. Generate spin-polarised DFT structures for a few magnetic arrangements and temperatures, and check that the reference data converge. Fit a model with spin as a per-atom input, then test it on the Curie temperature. Add cobalt and nickel. Check each addition on held-out energies and on thermal expansion. Keep the magnetic-moment output as a separate head, so you can see when the spin prediction is wrong.

## What counts

A solution meets the target if all four goals hold on the benchmark, including the blind Fe-Co-Ni set. Partial credit goes to a bcc iron model that meets the Curie temperature and thermal expansion goals, or to one that reproduces the Fe-Co-Ni energies without the high-temperature checks.
