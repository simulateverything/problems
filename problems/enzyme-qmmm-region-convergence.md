---
id: enzyme-qmmm-region-convergence
title: Automatic convergence checks for the quantum region size in enzyme models
short: Tests whether the quantum part of an enzyme model is big enough by growing it step by step, and reports where the reaction energy stops changing.
field: chemistry
tags:
- qm-region
- convergence
- enzymes
- qm-mm
- validation
difficulty: 46
benchmark: needed
status: open
reviewed: false
unlocks: Enzyme modellers could state how large their quantum region needs to be for a given reaction, and show that the answer is not an artefact of the cut.
target:
- metric: Change in reaction energy between the largest two quantum regions vs the converged value, held-out enzyme reactions
  goal: ≤ 1 kcal/mol
- metric: 'Pass/fail: the tool reports a convergence flag and the region size at which convergence is reached'
  goal: 'Yes'
- metric: Wall time for a full convergence series of five quantum-region sizes for a 15,000-atom enzyme, one 32-core CPU node
  goal: ≤ 2 days
compute: Each quantum region size needs its own quantum calculation. The largest is the most costly, and the whole series runs for days on a CPU node.
starting_points:
- name: CP2K
  url: https://github.com/cp2k/cp2k
  note: Open-source code with QM/MM options that can run the series of region sizes.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In an enzyme model, the quantum region holds the reacting groups and nearby residues. Its size is a choice. Too small, and the reaction energy depends on the cut. Too large, and the cost becomes prohibitive. Many published models do not show that the choice was checked.

A convergence test grows the quantum region step by step and watches the reaction energy. The test is simple in principle, but it needs a fixed growth rule and a clear stopping criterion, or the result can depend on who ran it.

The task is to build a tool that runs a fixed convergence series for an enzyme reaction, reports the energy changes, and flags whether the region is large enough. It must be tested on held-out enzyme reactions.

## Why it matters

Enzyme modellers would use it on day one to make a model defensible in a paper or a grant. It also tells a group how much cost a given accuracy needs.

## The benchmark

Status: **needed**.

Reference data are reaction energies from published enzyme studies, and converged quantum-region results from high-level references on a subset. The benchmark keepers hold out enzyme reactions not used in setting the growth rule. The harness reports the energy change at convergence and the flag on the stated CPU node.

## What exists today

Convergence checks on quantum region size are done by hand in many enzyme studies, and some groups publish their series. There is no standard growth rule or reporting format. Few open tools automate the check, and few test it on held-out reactions.

## Where to start

Start with a small enzyme reaction where the quantum region can be grown in fixed steps. Compute the reaction energy at each step and find the step where it stops changing. Write the growth rule down before testing. Then apply it to enzyme reactions held out from the rule design, and report how often the flag is raised.

## What counts

Meets the target if the energy change and the flag lines hold on held-out reactions within the stated time. Partial credit goes to a tool that reports convergence correctly for most reactions, even if the energy change misses target.
