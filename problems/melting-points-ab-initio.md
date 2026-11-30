---
id: melting-points-ab-initio
title: Melting points from first principles, automatically
short: A fully automated pipeline that predicts the melting point of an inorganic crystal within 5%, with no human in the loop.
field: materials
tags: [phase diagrams, free energy, foundation MLIPs, automation]
difficulty: 55
benchmark: needed
status: open
unlocks: Phase stability for high-throughput materials discovery, beyond the zero-temperature energies that databases contain today.
target:
  - metric: Melting temperature vs experiment, 100 benchmark compounds
    goal: Mean absolute percentage error ≤ 5%
  - metric: Calibrated uncertainty
    goal: ≥ 90% of experimental values inside the reported 95% interval
  - metric: Input
    goal: Composition and crystal structure only
  - metric: Cost
    goal: ≤ 50 GPU-hours per compound
compute: A few thousand GPU-hours to develop and validate.
starting_points:
  - name: MACE-MP and other foundation potentials
    url: https://github.com/ACEsuit/mace
    note: Universal potentials make large solid–liquid simulations affordable for almost any composition.
  - name: atomate2
    url: https://github.com/materialsproject/atomate2
    note: Workflow machinery for running many materials calculations without supervision.
  - name: pyiron
    url: https://pyiron.org
    note: Includes automated free-energy and melting workflows for metals.
proposed_by: simulateverything
added: 2026-12-01
---

## The short version

Materials databases list millions of crystals with their energies at absolute zero. Almost none list a melting point, one of the first things an engineer wants to know.

Predicting a melting point from scratch sounds simple: heat the crystal in a simulation until it melts. It isn't. A simulated crystal overheats far past its true melting point before it gives way, so you have to simulate solid and liquid side by side, or compute their free energies, carefully. Experts do this well, one material at a time.

Foundation machine-learned potentials now cover almost the whole periodic table. This problem asks for the pipeline on top: give it a crystal, get a melting point you can trust, no expert required.

## The benchmark

Status: **needed**. The benchmark needs a list of about 100 compounds with reliable experimental melting points across elements, oxides, halides and intermetallics, a held-out split, and a harness that hands the pipeline only a composition and structure.

## Where to start

- The solid–liquid coexistence method is robust and easy to automate. Free-energy routes are more precise but have more knobs.
- The biggest error will often be the potential, not the method. Fine-tuning on a few DFT liquid snapshots per compound may be enough.
- Report uncertainty honestly. The calibration target counts.

## What counts

A reproduced result meeting all four targets on the held-out compounds.
