---
id: gpu-side-chain-packing-engine
title: GPU side-chain packing that matches a reference packer
short: A fast way to place the side chains of amino acids onto a fixed protein backbone, running on a graphics card.
field: biology
tags:
- side-chain packing
- rotamers
- gpu
- protein design
- energy minimisation
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Design loops that test thousands of sequence variants per minute, because the side chains can be re-placed on a graphics card in the time it takes to read the output.
target:
- metric: Fraction of side-chain χ1 angles within 20° of the reference packer's answer, 500 held-out backbones
  goal: ≥ 0.90
- metric: Total packing energy, difference from the reference packer's energy, same rotamer library and score function
  goal: ≤ 0.5 kcal/mol per residue, median
- metric: Wall time for a 250-residue backbone, one H100 GPU
  goal: ≤ 0.5 s
- metric: Licence
  goal: OSI-approved, builds from source
compute: A GPU port of a known packing algorithm. Development needs a few weeks of engineering and a single GPU for testing.
starting_points:
- name: Rosetta
  url: https://github.com/RosettaCommons/rosetta
  note: A widely used packer and score function; the reference answers come from here.
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: A GPU molecular dynamics library whose kernel design is a useful model for a GPU energy routine.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A protein is a chain of amino acids. Each one has a side chain that points into the protein core or out to the solvent. Once the backbone is fixed, the side chains must be chosen and placed so they fit together without clashes. This is called side-chain packing.

The search is hard because each side chain can take many shapes, called rotamers. The number of combinations grows very fast with protein length. Good packers use clever search and careful energy terms, and they run on a single processor core.

The task is to write a GPU version of a well-known packing method. It should reproduce the reference answers closely and run in a fraction of a second for a typical protein.

## Why it matters

Protein designers and computational biologists who rebuild side chains after changing a backbone or a sequence. They use it on day one to score many design variants in a single session, which speeds up the loop of design, check and redesign.

## The benchmark

Status: **needed**.

Take a set of experimental protein backbones and fix a rotamer library and score function shared with the reference packer. The 500 test backbones are chosen after the GPU code is frozen, so no tuning touched them. Compare chosen χ1 angles and total packing energy against the reference answers on the same inputs. Time the GPU run on one H100 and report the median over all test backbones.

## What exists today

Mature CPU packers are available in Rosetta and other design suites and are accurate for their purpose. They run on one core and take seconds to minutes per backbone, which is slow for large design campaigns. GPU energy kernels exist for molecular dynamics, but a packer that runs on a GPU and matches a reference packer's energies closely is less common in open code.

## Where to start

Pick a rotamer library and a simple energy function first, so the target is clear. Write the self-energy and pair-energy terms as GPU kernels that work on a batch of residues at once. Use a graph-colouring scheme or a dynamic programming step on the GPU to handle the interactions. Check each term against the reference code one at a time before you combine them, because small sign or unit errors are the usual failure.

## What counts

Meeting all targets earns full credit. Partial credit goes to a GPU packer that meets the χ1 accuracy target and the speed target, even if the energy agreement is looser.
