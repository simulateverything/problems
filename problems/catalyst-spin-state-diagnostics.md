---
id: catalyst-spin-state-diagnostics
title: Automated spin-state and multireference checks for transition-metal catalysts
short: Flags the metal catalysts whose electronic structure is too tangled for a standard calculation, before a chemist trusts the result.
field: chemistry
tags:
- spin-state
- multireference
- transition-metals
- diagnostics
- catalysis
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Catalysis groups could know, before a long study, which catalysts need a more careful method and which will give reliable results with standard tools.
target:
- metric: Agreement of the flag with measured or high-level multireference evidence of strong correlation, held-out catalysts
  goal: ≥ 85%
- metric: Spin-state energy ordering vs high-level reference orderings, held-out first-row metal complexes
  goal: Correct ordering for ≥ 85% of pairs
- metric: Wall time for diagnostics on a 60-atom metal complex, one 16-core CPU node
  goal: ≤ 6 hours
compute: Needs a few standard calculations per complex, with a reduced multireference check on the metal centre. Cost is set by the check.
starting_points:
- name: Psi4
  url: https://github.com/psi4/psi4
  note: Open-source quantum chemistry code that can run the standard calculations used in diagnostics.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Transition metals have several electron configurations that lie close in energy. Standard methods can order them wrongly, and the wrong ordering can make a catalytic cycle look feasible when it is not. Spin state is the most common example.

Chemists often find out only after many calculations that a complex was too difficult for the method they used. A check at the start would save that work.

The task is to build a diagnostic that flags metal complexes whose electronic structure needs a more careful treatment, and to check that the flag and the predicted spin-state ordering agree with high-level reference evidence on held-out complexes.

## Why it matters

Catalysis chemists and inorganic groups would use it on day one to decide which method to trust for a new complex. It prevents months of work on a model that cannot give a reliable answer.

## The benchmark

Status: **needed**.

Reference data are spin-state energy orderings from published high-level multireference studies and measured spin-state properties where available. The benchmark keepers hold out first-row metal complexes not used in setting the diagnostic thresholds. The harness reports flag agreement and ordering accuracy on the stated CPU node.

## What exists today

Diagnostics for multireference character exist in several quantum chemistry codes and are widely used. They indicate strong correlation reasonably well, but the thresholds often come from organic molecules. Spin-state orderings for metal complexes remain a known problem, and few open diagnostics are tested on held-out complexes.

## Where to start

Begin with a set of first-row metal complexes with published high-level spin-state orderings. Run the standard calculations and compute a few diagnostics. Find thresholds that separate the cases where the standard method agrees with the reference. Test the thresholds on complexes held out from the fit. Report which metals the diagnostic handles poorly.

## What counts

Meets the target if the flag, ordering and timing lines all hold on held-out complexes. Partial credit goes to a diagnostic that correctly flags one metal family, with the family named.
