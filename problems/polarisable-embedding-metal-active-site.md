---
id: polarisable-embedding-metal-active-site
title: Polarisable embedding for metal active sites in proteins
short: Lets the protein around a metal-containing active site respond to the reaction, so that the quantum model is not too stiff.
field: chemistry
tags:
- polarizable-embedding
- metalloenzymes
- qm-mm
- active-site
- electrostatics
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Bioinorganic chemists could model reactions at metal centres in proteins with the surroundings responding, which changes whether a proposed mechanism looks plausible.
target:
- metric: Mean absolute error of reaction energies at metal active sites vs high-level cluster references, held-out sites
  goal: ≤ 3 kcal/mol
- metric: Change in computed barrier when the polarisable response is switched on, vs the effect measured in held-out mutants
  goal: Correct sign for ≥ 85% of mutants
- metric: Wall time for one QM/MM energy with polarisable embedding for a 15,000-atom protein, one 32-core CPU node
  goal: ≤ 1 day
compute: Polarisable embedding adds an iterative response step to each quantum energy. Runs take a day on a CPU node for a large protein.
starting_points:
- name: CP2K
  url: https://github.com/cp2k/cp2k
  note: Open-source code with QM/MM options, a base for adding a polarisable embedding.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In most QM/MM models, the classical part of the protein is a fixed set of point charges. This ignores that the protein responds to the reaction, and at metal centres that response can be large, because the metal's charge and spin are sensitive to its surroundings.

Full polarisation makes each energy calculation more costly, and the coupling between the quantum and classical parts must be handled carefully to avoid errors.

The task is to build a polarisable embedding for the protein environment around a metal active site, to check its energies against high-level cluster references, and to show that it changes predicted barriers in the right direction for held-out mutants.

## Why it matters

Bioinorganic chemists studying metalloenzymes, and groups designing metal-based drugs that act inside proteins, would use it on day one. It tells them whether a mechanism depends on protein response, which a fixed-charge model might miss.

## The benchmark

Status: **needed**.

Reference data are reaction energies from high-level cluster calculations on metal sites, and measured effects of mutations on barriers from published enzyme kinetics. The benchmark keepers hold out sites and mutants not used in tuning the polarisation model. The harness reports energy errors and the sign test on the stated CPU node.

## What exists today

Polarisable embedding exists in a few research codes, and fixed-charge QM/MM is standard. Polarisable models are costly to set up for metal sites, and the parameters are less well tested than for organic groups. Results can depend strongly on the cut between the layers, and few tools test these on held-out sites.

## Where to start

Start with a small metal site, such as a copper or iron centre in a model protein, where cluster references are available. Compare fixed-charge and polarisable embedding energies. Then test on a set of sites held out from the parameter choice. Keep the embedding cut and the iteration tolerance fixed in all tests, and report how the result changes when they are varied.

## What counts

Meets the target if the energy line, the sign test and the timing line all hold on held-out sites and mutants. Partial credit goes to a model that gets the energy within target for one metal type, with the type named.
