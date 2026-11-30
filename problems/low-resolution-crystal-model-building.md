---
id: low-resolution-crystal-model-building
title: Building atomic models into weak crystallographic maps automatically
short: A tool that builds a protein model into a poor-quality X-ray map, where existing automatic builders often fail.
field: biology
tags:
- x-ray crystallography
- model building
- low resolution
- refinement
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Crystallographers could finish structures that stall at low resolution, which covers many membrane proteins and large complexes.
target:
- metric: Fraction of backbone atoms placed within 1.5 Å of the deposited model, on held-out maps at 3.5 to 4.5 Å resolution
  goal: ≥ 80%
- metric: 'Sequence register accuracy: fraction of residues assigned to the correct position in the chain, same held-out maps'
  goal: ≥ 85%
- metric: Wall time per structure of 500 residues, one 16-core CPU node
  goal: ≤ 2 h
compute: Development needs a few hundred CPU-hours on public maps. Each structure takes a couple of hours.
starting_points:
- name: Phenix
  url: https://phenix-online.org
  note: Open crystallography suite that includes automated model building.
- name: CCP4
  url: https://www.ccp4.ac.uk
  note: Open crystallography software suite, a source of map tools and refinement programs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An X-ray crystal structure is built by fitting atoms into a map of electron density. At high resolution, the atoms are easy to see. At low resolution, typically worse than about 3.5 Å, the chain blurs and the side chains disappear, and many automatic builders produce broken or wrongly ordered models.

Building by hand takes weeks, and the outcome depends on the builder's judgement. Automatic tools work well on good maps, but they assign residues to the wrong place in the chain when the density is poor. Errors in the chain register, once made, carry through the rest of the model and can be hard to spot.

The problem asks for a tool that takes a low-resolution crystallographic map and a sequence, and returns an atomic model with the chain correctly ordered. It should flag the regions where the density is too weak to trust, rather than filling them with confident-looking atoms.

## Why it matters

Crystallographers who work on large or membrane proteins rely on low-resolution maps for their projects. On day one, a team would run the tool on a stalled dataset and get a first model to refine, rather than waiting months for hand building.

## The benchmark

Status: **needed**.

Reference models are deposited crystal structures in the wwPDB archive, with their maps from the same deposition, held out by protein family. A blind set of recent low-resolution structures, kept back by the benchmark keepers, gives the final score. The harness reports backbone placement, register accuracy, and wall time on one 16-core CPU node, and checks that flagged regions match the poorly defined density.

## What exists today

Phenix and CCP4 include automatic model building that handles medium-resolution maps well. At low resolution, their output often needs substantial manual correction, and the register of the chain is the common failure. Experimental phasing and map quality limit what any builder can achieve, and results are reported on a small number of cases.

## Where to start

Start from a fragment-based or template-based chain tracer, then order the chain using sequence-based scoring against the density. Add a confidence flag for weak regions. Test on maps held out by family, and check register accuracy with the sequence alone as a control. Refine the best model with an automated refinement step.

## What counts

Full credit needs the backbone, register and runtime targets on the blind set. Partial credit goes to a builder that meets the backbone target on maps better than 4 Å and flags the weak regions it cannot place.
