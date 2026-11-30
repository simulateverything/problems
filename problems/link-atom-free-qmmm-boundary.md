---
id: link-atom-free-qmmm-boundary
title: A QM/MM boundary that does not distort the reactive core
short: A way to cut the quantum region out of a protein that leaves the chemistry at the cut as accurate as the rest.
field: biology
tags:
- qm/mm
- boundary
- link atoms
- enzymes
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Enzyme models could place the quantum region where the chemistry happens, without the cut distorting bonds next to the reaction.
target:
- metric: Energy error of QM/MM against full quantum calculations for cut-bond test systems, in the reaction region
  goal: ≤ 1 kcal/mol
- metric: Gradient error at the cut bond against full quantum reference, same test systems
  goal: ≤ 5% of the gradient norm
- metric: Overhead of the boundary treatment, against plain QM/MM, one H100 GPU
  goal: ≤ 10% extra time
compute: Testing needs a set of full quantum calculations on cut-bond systems, each a few hundred atoms, run on a cluster over a few weeks.
starting_points:
- name: AmberTools
  url: https://ambermd.org
  note: Open biomolecular tools, including QM/MM interfaces to common quantum codes.
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open quantum chemistry package for building full reference calculations.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In QM/MM, the quantum region is cut out of the protein, and the bonds that cross the cut need special handling. The most common fix adds a fake hydrogen atom at each cut, called a link atom. It works, but the link atom can distort the electron density next to the reaction, which is exactly where accuracy matters most.

Other boundary schemes exist, such as frozen orbitals and localised boundary orbitals. They reduce some distortions but add complexity, and they can be fragile when the cut lies close to a bond that changes during the reaction. Users often choose the cut by eye and check only one reaction.

The problem asks for a boundary treatment that gives energies and gradients close to a full quantum calculation at the cut, works for cuts through single bonds that are chemically active, and adds little cost. It should be checked on cuts in different chemical settings, not only on one convenient example.

## Why it matters

Enzyme modellers and drug design teams depend on the reaction energies near the cut being right. On day one, a team would move the cut to a new position and check that the barrier does not change.

## The benchmark

Status: **needed**.

Reference energies and gradients come from full quantum calculations of cut-bond test systems, generated with an open code such as PySCF or an equivalent quantum code, with the same level of theory on both sides of the comparison. Test systems are held out by bond type and chemical setting, and a blind set of cut systems generated after the method is frozen gives the final score. The harness reports energy and gradient errors, and the overhead on one H100 GPU.

## What exists today

Link-atom schemes are the default in most QM/MM codes, and they are robust for simple cuts. Frozen-orbital and localised-orbital schemes give better results in some tests, but they are less common in production codes. Errors near the cut of one to a few kcal/mol are reported for standard schemes, and few studies test many cut types.

## Where to start

Build a test set of cut bonds in small enzyme-like systems, with full quantum references. Compare link atoms, frozen orbitals and a hybrid scheme, measuring energy and gradient errors. Fit the correction to a simple form that depends on the cut bond type. Validate on bond types held out from the fit, and check for smooth energy changes as the cut moves.

## What counts

Full credit needs the energy, gradient and overhead targets on the blind set. Partial credit goes to a boundary scheme that meets the energy target on one bond class, with its failures on other classes reported.
