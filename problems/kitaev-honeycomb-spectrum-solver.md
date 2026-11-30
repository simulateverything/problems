---
id: kitaev-honeycomb-spectrum-solver
title: A solver for the Kitaev honeycomb model with its gauge sector
short: A numerical solver for the Kitaev honeycomb model that handles its emergent gauge fields and gives the spectrum of its Majorana excitations.
field: quantum-matter
tags:
- kitaev-model
- honeycomb
- majorana-fermions
- gauge-fields
- spin-liquid
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could compare the spectrum of Kitaev-type materials with a solved model, including the gauge sector that a simple spin-wave picture misses.
target:
- metric: Ground-state energy per site of the isotropic Kitaev honeycomb model on a 24-site cluster in the flux-free sector, against the exact value, absolute error
  goal: ≤ 10⁻⁶
- metric: Majorana spectrum at 20 momenta, against a converged reference code, maximum error
  goal: ≤ 10⁻³
- metric: Wall time for one flux-sector scan on a 96-site cluster, one 16-core CPU node
  goal: ≤ 6 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Minutes for small clusters on a laptop. The flux-sector scan on 96 sites takes hours on one node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The Kitaev honeycomb model is an exactly solvable spin model. Its spins split into itinerant Majorana fermions and a set of static gauge fields, and the ground state lies in a sector with a fixed pattern of those fields. It is a benchmark for spin liquid theory and a reference for Kitaev-type materials.

The solvable structure holds for the ideal model, but real materials add terms that break the solution. Finding the right flux sector for a given cluster takes a search, and a wrong sector gives a plausible but incorrect energy.

The task is to write a solver for the Kitaev honeycomb model that finds the lowest-energy flux sector on finite clusters, gives the Majorana spectrum, and matches an exact reference on small clusters. It must handle the held-out parameter sets with added terms.

## Why it matters

Theorists and experimentalists studying Kitaev-type magnets would use it on day one to get the reference spectrum and flux sector, to test whether a material's data is consistent with the model.

## The benchmark

Status: **needed**.

The exact energy of the isotropic model on a 24-site cluster in the flux-free sector is the reference for the energy test. The Majorana spectrum is compared with a converged reference code on held-out parameter sets, including added terms, chosen by the benchmark keepers after the solver is frozen. Reference hardware is one 16-core CPU node. The harness reports the energy error, the spectrum error and the run time.

## What exists today

The Kitaev honeycomb model is solved by free Majorana fermions for each gauge sector, and the flux-sector search is standard in research codes for small clusters. Solutions for added terms are approximate or numerical. Open solvers with documented flux searches on held-out parameters are limited.

## Where to start

Build the 24-site cluster in the flux-free sector and check the energy against the exact value. Add the flux-sector scan and confirm the ground-state sector. Compute the Majorana spectrum at 20 momenta and compare with the reference code. Then add a weak extra term and run the held-out parameter sets, reporting where the sector changes.

## What counts

Meets the target if the energy, spectrum and time lines hold on held-out parameters. Partial credit goes to the exact energy on the 24-site cluster and to a flux-sector scan that finds the reference sector on held-out parameters.
