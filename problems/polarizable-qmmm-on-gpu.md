---
id: polarizable-qmmm-on-gpu
title: Polarisable embedding for enzyme QM/MM, run on graphics processors
short: A way to let the protein respond to the quantum region on a GPU, so the electric field around a reaction is modelled properly.
field: biology
tags:
- polarisable embedding
- qm/mm
- gpu
- electrostatics
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Enzyme reaction energies could include how the protein's electric field responds to the reaction, which current fixed-charge models miss.
target:
- metric: Change in reaction barriers from polarisation, against a reference polarisable QM/MM study on held-out enzyme reactions
  goal: MAE ≤ 1 kcal/mol in the polarisation effect
- metric: Wall time per dynamics step with a 200-atom quantum region and a 50,000-atom protein, one H100 GPU
  goal: ≤ 1.5 times that of fixed-charge QM/MM
- metric: Energy conservation over a 10 ps run, against the reference implementation
  goal: drift ≤ 0.1 kcal/mol per ps
compute: Implementation and testing need several GPU-months. Production runs cost about the same as fixed-charge QM/MM.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: Open GPU molecular dynamics code, useful for the classical side and for testing.
- name: CP2K
  url: https://www.cp2k.org
  note: Open code with QM/MM machinery that can serve as a reference implementation.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a standard QM/MM model, the protein is a set of fixed point charges. Those charges do not react to the quantum region. In reality, the protein's electric field shifts as the reaction proceeds, and that shift can change the barrier by a few kcal/mol. Polarisable embedding lets the protein respond, which is more faithful but much more expensive.

The cost comes from solving for the induced dipoles of every atom in the protein at each step. On graphics processors, the work is easy to spread across cores, but it is hard to keep the energy conserved and the forces consistent when the response is iterated. Current implementations are slow enough that they are used for single structures, not for dynamics.

The problem asks for a GPU implementation of polarisable embedding for enzyme QM/MM that gives reaction barriers close to a reference polarisable study, runs dynamics at a cost close to fixed-charge QM/MM, and keeps energy conserved over a short run.

## Why it matters

Enzyme mechanism groups and drug design teams want to know whether the protein's electric field is part of why an enzyme is fast. On day one, a team would compare barriers with and without polarisation for a series of mutants, to find which residues shape the field.

## The benchmark

Status: **needed**.

Reference polarisation effects come from published polarisable QM/MM studies of enzyme reactions and from calculations with a reference code on fixed test systems. Reactions are held out by enzyme family, and a blind set generated after the code is frozen gives the final score. The harness measures the polarisation effect on barriers, step time on one H100 GPU relative to fixed-charge QM/MM, and energy drift over a 10 ps run.

## What exists today

Polarisable embedding is implemented in several QM/MM codes, and it is used mostly for single-point energies on fixed structures. Dynamics with polarisation is slower and less widely tested. The size of the polarisation effect varies between studies, and few groups have validated it across many enzyme families.

## Where to start

Profile the induced-dipole solver in an open QM/MM code and move the matrix-vector steps to the GPU, keeping the iteration tolerance tight. Use a predictor for the starting dipoles to cut iterations. Validate the single-point energies against a reference implementation first, then check energy drift in short dynamics before running the full benchmark.

## What counts

Full credit needs all three targets on the blind set. Partial credit goes to an implementation that matches the reference energies and meets the drift target, even if the step-time target is missed.
