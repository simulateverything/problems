---
id: exact-symmetry-assembly-backbone-design
title: Backbones for symmetric protein assemblies, exactly symmetric
short: A method that designs protein shapes built from identical copies arranged in a ring or a cage, with the symmetry guaranteed rather than approximate.
field: biology
tags:
- protein design
- symmetry
- assemblies
- backbone generation
- diffusion
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could design multi-protein cages and rings that self-assemble from one gene, for uses such as vaccine displays and molecular containers.
target:
- metric: Symmetry error of generated assemblies, Cα RMSD between a subunit and its symmetry copies, 500 generated designs
  goal: ≤ 0.01 Å
- metric: Fraction of designs whose predicted structure, from a fixed structure predictor, matches the target symmetric assembly with RMSD ≤ 2 Å
  goal: ≥ 0.5
- metric: Wall time for one icosahedral 60-subunit assembly design, one H100 GPU
  goal: ≤ 15 min
- metric: Licence
  goal: OSI-approved, weights and code public
compute: Training a generative backbone model on structural data, a few hundred GPU-days. Generating designs needs a single GPU per run.
starting_points:
- name: RFdiffusion
  url: https://github.com/RosettaCommons/RFdiffusion
  note: An open diffusion model for protein backbones, with support for symmetric design.
- name: Rosetta
  url: https://github.com/RosettaCommons/rosetta
  note: A long-standing toolkit with symmetric design modes, useful as a reference.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many natural proteins form rings, cages and sheets by stacking identical copies of one chain. Designers want the same ability: a single gene that folds and assembles into a chosen symmetric shape. Current generative tools can make good single chains, but when asked for symmetry they often give designs that are close to symmetric but not exact.

The difficulty is that small asymmetries add up. A design that is off by an angstrom in one place may fail to assemble. The model must respect symmetry during generation, not only at the end, and the design must still fold into a sequence that a structure predictor recovers.

The task is to build an open backbone generator that produces exactly symmetric assemblies for the common cyclic, dihedral and icosahedral groups, and that keeps the designs foldable.

## Why it matters

Protein designers who want self-assembling nanostructures, and vaccine teams who need repeated antigen displays. They use it on day one to generate a set of candidate cages, then pick a few to take to sequence design and a structure check.

## The benchmark

Status: **needed**.

Train on public structures of symmetric assemblies from the Protein Data Bank database (experimental structures), and hold out assemblies released after the training cutoff. For each generated backbone, measure symmetry error directly on the coordinates, then design a sequence with a fixed inverse-folding model and predict the structure of the assembly with a fixed predictor. Report symmetry error, recovery rate and wall time on one H100.

## What exists today

Diffusion-based generators can design symmetric oligomers and have produced several working designs in published work. Their symmetry is often enforced in a way that leaves small errors, and their success rate varies with the symmetry group and the size of the assembly. Open code covers the common groups, but icosahedral cages of many sizes are harder to get right.

## Where to start

Start with a backbone generator that works on single chains and add symmetry by generating one subunit and applying the group operations exactly. Check the symmetry error on every output before you run any slower step. Test on cyclic and dihedral groups first, then move to the icosahedral case. Save the full set of generated backbones so others can reproduce the success rate.

## What counts

Meeting all targets earns full credit. Partial credit goes to a generator that meets the exact symmetry target and the predicted-assembly target on at least one cyclic group.
