---
id: gpu-effective-core-potential-integrals-heavy-elements
title: GPU integrals for effective core potentials in heavy-element molecules
short: A graphics-card version of the integral steps needed for molecules containing heavy atoms, checked against trusted codes.
field: chemistry
tags:
- gpu
- effective core potentials
- integrals
- heavy elements
- relativistic
difficulty: 66
benchmark: needed
status: open
reviewed: false
unlocks: Hartree-Fock and density functional runs on molecules with heavy metals could use the same fast GPU path as light-element molecules.
target:
- metric: Maximum deviation in one- and two-electron integral matrices versus a trusted CPU reference code, same effective core potential and basis, held-out molecules containing elements from periods 4 to 6
  goal: ≤ 10⁻⁶ hartree
- metric: Wall time for a Hartree-Fock single point on a 20-atom molecule with a heavy metal, one H100 GPU
  goal: ≤ 10 min
- metric: Speedup over the same calculation on one 32-core CPU node with the reference code
  goal: ≥ 10 times faster
compute: A few CPU-months to derive the potential integral forms, port them, and check them on each element group. Validation is the largest cost.
starting_points:
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code with effective core potential support on the CPU, the reference for every matrix.
- name: gpu4pyscf
  url: https://github.com/pyscf/gpu4pyscf
  note: GPU extension of PySCF whose light-element integral kernels can be extended to these terms.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Heavy atoms are often treated with effective core potentials, which replace the inner electrons with a fitted function. These potentials add integral terms that have a different form from the ones used for light atoms, and most GPU codes do not yet handle them. As a result, molecules with heavy metals run only on the CPU, where they are slow.

The problem is to port the integral steps for effective core potentials to a graphics card, so that Hartree-Fock and density functional energies for molecules with heavy atoms run as fast as light-element molecules. The port must match a trusted CPU code to a tight tolerance for each element group, and it must not drop terms that matter for heavy atoms.

A working port would bring heavy-metal chemistry onto the same fast path as the rest of the periodic table.

## Why it matters

Catalyst and materials chemists working with palladium, gold or lanthanides often run dozens of calculations for each study. On day one, a team could screen a set of heavy-metal ligand variants in an afternoon on one GPU.

## The benchmark

Status: **needed**.

Reference matrices come from the CPU effective core potential code for the same potentials and basis sets, produced before the port is frozen. A held-out set of heavy-element molecules from periods 4 to 6 is chosen once by the benchmark keepers. The harness compares matrix elements and the converged energy, and times a 20-atom Hartree-Fock single point on one H100 and on one 32-core CPU node.

## What exists today

Effective core potentials are supported on the CPU in several open codes, and some GPU codes handle them for a subset of elements. Coverage across the periodic table is incomplete, and the tolerance is not always documented. Many heavy-element calculations therefore stay on CPU clusters.

## Where to start

Begin with one heavy element and one simple basis, and match the CPU one-electron integrals first. Add the two-electron potential terms and check each against the reference. Extend to a second element group, and watch for any term that works for light elements but fails for heavy ones. Record the tolerance for every element tested.

## What counts

A submission meets the target if held-out matrices agree to 10⁻⁶ hartree and a 20-atom heavy-metal Hartree-Fock single point runs within 10 minutes on one H100. Partial credit goes to a validated port for one element group and to a per-element tolerance table.
