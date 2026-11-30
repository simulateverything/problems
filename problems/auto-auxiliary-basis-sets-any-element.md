---
id: auto-auxiliary-basis-sets-any-element
title: Automatic auxiliary basis sets for any element
short: A method that builds the helper basis sets used to speed up chemistry calculations, for any element, without hand tuning.
field: chemistry
tags:
- basis sets
- density fitting
- electronic structure
- automation
- open source
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Anyone could run fast density-fitted chemistry on a new element or ligand without waiting for a specialist to tune a basis set by hand.
target:
- metric: Error in MP2 correlation energy versus the same calculation with a hand-tuned auxiliary basis, averaged over a test set of organic and inorganic molecules
  goal: ≤ 0.1 kcal/mol mean absolute error
- metric: 'Coverage: fraction of elements from H to Rn for which a valid auxiliary basis is produced and passes the test set'
  goal: ≥ 95% of elements
- metric: Wall time to generate one auxiliary basis for one element, one 8-core CPU node
  goal: ≤ 30 min
compute: A few CPU-days to optimize exponents for each element, then a test run per element. No GPU is needed.
starting_points:
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open Python quantum chemistry code with density fitting that can be used to test new auxiliary sets.
- name: Basis Set Exchange
  url: https://www.basissetexchange.org
  note: Public library of published basis sets, useful as the hand-tuned reference.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many chemistry codes split the electron repulsion integrals into simpler pieces. This trick is called density fitting, and it only works well if a second set of basis functions, called the auxiliary basis, is chosen carefully. Today that choice is made by hand, usually by a small group of specialists, and most elements have only a few tuned versions.

The problem is to write a program that builds a good auxiliary basis for any element automatically. The program should choose the number of functions, their exponents and their angular momenta from the element and a rule for the target accuracy. It should then check the result on a set of test molecules.

A working tool would let every chemist run density-fitted calculations on unusual elements and new ligands with the same confidence as on carbon and nitrogen.

## Why it matters

Computational chemists, drug designers and materials scientists use density fitting in almost every routine calculation. A chemist working on a new catalyst with an unusual metal would use the tool on day one to start a calculation without searching the literature for a suitable basis.

## The benchmark

Status: **needed**.

Reference values come from calculations with published, hand-tuned auxiliary basis sets for the elements that have them, using the same orbital basis. The harness measures the correlation energy error on a held-out set of molecules that the optimizer never sees, chosen once and kept by the benchmark keepers. Speed is measured on one 8-core CPU node.

## What exists today

Standard auxiliary sets exist for many main-group elements and some transition metals, but coverage thins out quickly for heavy elements. Several codes ship tuned sets and some have automatic rules, but these are often less accurate than hand-tuned ones. Errors of a few tenths of a kcal/mol are common when a set is used outside its intended class of molecules.

## Where to start

Begin with the published hand-tuned sets for light elements and fit a parametric form for the exponents against energy errors on small test molecules. Use an optimizer that handles the loss directly. Check transfer by holding out whole element groups. Try a simple rule first: scale the exponents of the orbital basis by a fixed factor, then refine per element. Keep a log of failures and their causes, since the coverage target counts how many elements work, not only the best ones.

## What counts

A submission meets the target if it covers at least 95% of elements and hits the 0.1 kcal/mol error on the held-out set. Partial credit goes to working sets for light elements, to a validated automatic rule, and to a test harness that others can rerun.
