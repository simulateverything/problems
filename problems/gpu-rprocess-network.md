---
id: gpu-rprocess-network
title: A nuclear reaction network fast enough for every cell
short: Evolve thousands of isotopes inside every cell of a neutron-star-merger simulation, on GPUs, in step with the fluid.
field: astrophysics
tags: [r-process, reaction networks, stiff ODEs, GPU]
difficulty: 50
benchmark: needed
status: open
unlocks: Merger and supernova simulations where nuclear heating and composition feed back on the flow, instead of being added afterwards.
target:
  - metric: Network size
    goal: ≥ 5,000 species, full reaction library including fission
  - metric: Final abundances vs a reference CPU network, benchmark trajectories
    goal: Within 1% for every species above 10⁻⁶ mass fraction
  - metric: Throughput, 100,000 independent trajectories
    goal: ≤ 1 hour on one 8-GPU node
compute: Small. One GPU for development, one node for the throughput test.
starting_points:
  - name: SkyNet
    url: https://bitbucket.org/jlippuner/skynet
    note: An open, general nuclear network used for r-process studies. A natural reference.
  - name: WinNet
    url: https://github.com/nuc-astro/WinNet
    note: Another open, large reaction network.
  - name: AMReX Microphysics
    url: https://github.com/AMReX-Astro/Microphysics
    note: GPU reaction networks used inside hydrodynamics codes, for smaller networks.
proposed_by: simulateverything
added: 2026-12-01
---

## The short version

About half of the elements heavier than iron, including most of the gold and platinum on Earth, were made by the r-process: a burst of rapid neutron captures lasting about a second, in events like neutron-star mergers. Following it means tracking thousands of kinds of nucleus and tens of thousands of reactions between them.

That bookkeeping, a "reaction network", is a stiff set of equations that is expensive to solve. So merger simulations follow the fluid with a tiny network, or none, and run the full network afterwards on a few sample trajectories. The nuclear heating never feeds back into the flow.

This problem asks for a network fast enough to run in every cell, on the GPUs the fluid already runs on.

## The benchmark

Status: **needed**. The benchmark needs a set of thermodynamic trajectories from merger simulations, pinned reaction rates, final abundances from an established CPU network, and a throughput harness on reference hardware. Every input already exists in public form; this is assembly work. Trajectories for the final check come from a hidden pool, so a network can't be tuned to the public ones.

## Where to start

- Implicit integration with sparse, batched linear solves. The sparsity pattern is the same for every cell, so the symbolic work is done once.
- Batch thousands of cells per GPU kernel.
- Nuclear statistical equilibrium at high temperature is a separate, cheaper solve. Switch over cleanly.

## What counts

A reproduced result meeting all three targets.
