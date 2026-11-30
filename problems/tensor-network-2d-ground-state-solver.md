---
id: tensor-network-2d-ground-state-solver
title: Tensor network solver for 2D quantum ground states
short: A method that finds the lowest-energy state of a large two-dimensional quantum system, the kind of state that simple methods miss.
field: methods
tags:
- tensor-network
- quantum-many-body
- ground-state
- dmrg
- peps
difficulty: 85
benchmark: needed
status: open
reviewed: false
unlocks: Condensed matter groups could compute ground states of realistic two-dimensional models accurately enough to tell competing phases apart.
target:
- metric: 'Ground-state energy per site against exact diagonalisation on 4×4 and 4×5 lattices, and against quantum Monte Carlo on 12×12 lattices of a spin model with no sign problem: relative error'
  goal: ≤ 10⁻⁴
- metric: 'Energy per site on a 16×16 frustrated lattice model at a held-out parameter point, against a converged reference run by the benchmark keepers at much larger bond dimension: absolute error per site'
  goal: ≤ 10⁻³
- metric: Wall time for a 16×16 lattice to energy convergence at 10⁻⁵, one H100 GPU
  goal: ≤ 24 h
- metric: Licence of the code
  goal: OSI-approved, builds from source
compute: Several GPUs for a few days per model, and large memory for the largest bond dimensions. Development can run on one GPU and a multi-core node.
starting_points:
- name: ITensor
  url: https://github.com/ITensor/ITensor
  note: An open tensor network library with DMRG and matrix product state tools, a base for one-dimensional and small two-dimensional runs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A quantum system with many interacting particles has a ground state, its lowest-energy configuration, that is extremely hard to store exactly. Its size grows exponentially with the number of particles. Tensor networks store such states in a compressed form. In one dimension these methods are the standard tool and are very accurate. In two dimensions the same compression works less well, because the links between neighbouring sites form loops that the simple one-dimensional methods cannot handle.

For many open questions in magnetism and superconductivity, the answer depends on fine differences in energy between candidate states on two-dimensional lattices. Errors of a few per cent in energy are not enough to decide between them. Quantum Monte Carlo fails for some models because of the sign problem, and exact diagonalisation only reaches small systems.

The problem asks for a two-dimensional tensor network method that reaches high accuracy on lattices as large as 16 by 16 sites, and that runs on a modern GPU in about a day.

## Why it matters

Condensed matter physicists and quantum materials researchers compare candidate phases by their energies. On day one, a group would run the method on a model they care about, compare energies across a set of lattice sizes, and decide which candidate phase is worth further study.

## The benchmark

Status: **needed**.

The reference uses exact diagonalisation on small lattices, quantum Monte Carlo on models without a sign problem, and high-bond-dimension runs of established codes on larger lattices. Model parameters and lattice sizes are fixed in advance. Held-out parameter points are chosen by the benchmark keepers and released only after the code is frozen. The harness reports relative energy error per site, and wall time on one H100 GPU for a 16 by 16 lattice to a set convergence level.

## What exists today

Density matrix renormalisation group and matrix product state codes are highly accurate in one dimension and are the standard open tools. Two-dimensional methods, such as projected entangled pair states and related approaches, exist, and open implementations are available for some models. Accuracy on frustrated two-dimensional systems at large sizes is often limited, and convergence can be slow and hard to verify.

## Where to start

Start with a one-dimensional DMRG run in ITensor and reproduce known energies, so the code is trusted. Move to a small two-dimensional lattice and compare with exact diagonalisation. Then try a projected entangled pair state approach with a simple contraction method, and measure the error against bond dimension. Use reference energies at small sizes to choose the approximation, and only then move to large lattices. Track convergence with the energy variance as well as the energy.

## What counts

Meeting the small-lattice and held-out energy lines, together with the time line, earns full credit. Partial credit goes to a method that reproduces small-lattice energies but cannot reach 16 by 16 within the time line.
