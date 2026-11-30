---
id: automatic-active-space-selection
title: Automatic active-space choice for multireference excited states
short: Picks the right electrons and orbitals for hard excited-state calculations, so that chemists do not have to guess them by hand.
field: chemistry
tags:
- multireference
- casscf
- active-space
- excited-states
- automation
difficulty: 42
benchmark: needed
status: open
reviewed: false
unlocks: Multireference calculations on organic chromophores and transition-metal complexes could be set up in minutes by someone who is not a specialist in the method.
target:
- metric: Vertical excitation energies vs CASPT2 or NEVPT2 results with an expert-chosen active space, held-out set of organic chromophores
  goal: ≤ 0.1 eV mean difference
- metric: Fraction of held-out molecules where the automatic choice agrees with the expert choice within the same energy tolerance
  goal: ≥ 90%
- metric: Wall time for the active-space selection step on a 40-atom molecule, one 16-core CPU node
  goal: ≤ 30 min
compute: Each selection run needs a few CASSCF-level calculations on a small CPU node. Building the reference set of expert choices is the slow part of the work.
starting_points:
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open-source code with CASSCF and related multireference tools to build a selector on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Some molecules have electrons that one simple picture cannot describe. Their excited states need a multireference method, which works in a small set of electrons and orbitals called the active space. Choosing that set is part art. A poor choice gives energies that look precise and are wrong.

Experts choose active spaces by reading orbitals and occupation numbers, and by trial. This does not scale to large screening studies, and two experts can disagree.

The task is to write a selector that proposes an active space from orbital and occupation data, and to show that its choices give energies close to expert ones on molecules it has not seen.

## Why it matters

Computational chemists who study light absorption in organic dyes and metal complexes would use it on day one. It lets a student set up a hard calculation without a specialist, and it gives a reproducible choice that a group can record in a paper.

## The benchmark

Status: **needed**.

Reference data are excitation energies from published CASPT2 or NEVPT2 calculations with expert-chosen active spaces, plus regenerated reference runs for molecules not in the literature. The held-out set is kept by the benchmark keepers and includes molecules added after the selector is frozen. The harness reports energy error and agreement with the expert choice on the stated CPU node.

## What exists today

Several automated active-space schemes exist. Some are built into open codes, and they use orbital occupations or entanglement measures. They work well on many cases, but they still need checks by an expert on difficult molecules, and their choices can change between nearby geometries. Manual selection remains the standard for the hardest cases.

## Where to start

Start with small conjugated molecules, where the right orbitals are easy to recognise. Compare occupation numbers and orbital entanglement from a cheap calculation with expert choices. Then test on larger chromophores and transition-metal complexes. Write each choice down with its reason so that failures can be read. Keep the selector deterministic, so that the same input always gives the same answer.

## What counts

Meets the target if both the energy line and the expert-agreement line hold on the held-out set. Partial credit goes to a selector that matches experts on at least 70% of cases, or that flags the cases where it is unsure.
