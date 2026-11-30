---
id: interacting-z2-invariant-green-function
title: An interacting Z2 invariant from the Green's function
short: A tool that computes a topological invariant for interacting electrons from the Green's function, so that phases can be classified beyond free-electron rules.
field: quantum-matter
tags:
- topological-invariant
- green-function
- interacting-electrons
- z2-invariant
- classification
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Theorists could classify interacting topological insulators and superconductors in models where band-theory invariants no longer apply.
target:
- metric: Z2 invariant of the Kane-Mele model with interactions in a phase with a known answer, against the exact integer value, pass/fail
  goal: Correct label on all test points
- metric: Fraction of 30 held-out interacting models where the Z2 label matches a converged reference, one 16-core CPU node
  goal: ≥ 90%
- metric: Wall time for one invariant on a 6×6 lattice with 4 orbitals, one 16-core CPU node
  goal: ≤ 6 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Hours per model on one CPU node. Quantum Monte Carlo or exact methods supply the Green's function.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The Z2 invariant separates topological from trivial insulators in time-reversal symmetric systems. For free electrons it comes from the band structure, which breaks down once electrons interact. Interactions can change the band picture and even create new phases, so a method that works from the many-body state is needed.

One route uses the zeros of the single-particle Green's function, which can be found in a calculation and still define a topological index. The zeros are hard to locate numerically, and the answer depends on how the Green's function is continued to real frequencies or to the imaginary axis.

The task is to build a tool that computes the Z2 invariant from the Green's function of an interacting model on a small lattice. It must give the correct label on the Kane-Mele model and match a converged reference on held-out interacting models.

## Why it matters

Theorists classifying interacting topological phases would use it on day one to label a numerical result correctly, which is needed before comparing it with a theory of the phase.

## The benchmark

Status: **needed**.

The Kane-Mele model with known Z2 labels gives the exact test points. The held-out interacting models are chosen by the benchmark keepers after the tool is frozen, and their reference labels come from a converged calculation with a second method on the same lattices. Reference hardware is one 16-core CPU node. The harness reports the label accuracy and the run time.

## What exists today

Green's function zero methods for interacting invariants are in the research literature and have been applied to a few models. The zeros are hard to find accurately, and the labels can depend on the method. Open tools with documented label accuracy are not established.

## Where to start

Compute the Green's function of the free Kane-Mele model and check the Z2 label in both phases. Add weak interactions on a small lattice and track the zeros as the coupling grows. Test the invariant against a second calculation on the same lattice. Then run the held-out models and compare labels.

## What counts

Meets the target if the label accuracy and time lines hold on held-out models. Partial credit goes to correct labels on the free Kane-Mele model in both phases and to a label that does not change under weak interaction on three test models.
