---
id: enzyme-reaction-path-search-qmmm
title: Automated reaction path search for enzyme steps in QM/MM
short: A method that finds the route a reaction takes inside an enzyme, from the starting state to the product, without a human guiding each step.
field: biology
tags:
- reaction paths
- qm/mm
- enzymes
- transition states
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Mechanistic enzymologists could test several proposed mechanisms per enzyme, and drug teams could see which steps an inhibitor would block.
target:
- metric: Barrier height along the path, against a higher-level QM/MM or cluster reference, on held-out enzyme steps
  goal: MAE ≤ 2 kcal/mol
- metric: Fraction of held-out steps where the search finds the reference path without manual guidance
  goal: ≥ 80%
- metric: Wall time per enzyme step with a 150-atom quantum region, one H100 GPU plus one 32-core CPU node
  goal: ≤ 48 h
compute: Development and testing need thousands of QM/MM single-point and gradient calculations. A single reaction path should take a few days on a modest cluster.
starting_points:
- name: CP2K
  url: https://www.cp2k.org
  note: Open code with QM/MM and transition state tools for condensed and biomolecular systems.
- name: ORCA
  url: https://www.faccts.de/orca
  note: Widely used quantum chemistry package, free for academic use, for high-level reference energies.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A chemical reaction in an enzyme goes through a transition state, a fleeting high-energy shape that sets how fast the reaction runs. Finding the path from the reactant to the product, and the transition state on it, is the core task of enzyme mechanism studies. The height of that barrier decides whether a proposed mechanism is plausible.

Doing this in a protein is hard. The path is set by many weakly bound atoms that move together, and the search can fall into the wrong valley. Users usually guide the search by hand, by choosing the bonds that change and starting structures from intuition. That is slow, and two users can get different answers from the same enzyme.

The problem asks for a method that takes a reactant structure and a product structure inside an enzyme, and returns a reaction path with its transition state and barrier, without manual guidance. It should recover the same path a careful expert would choose, and it should say when it has found more than one plausible route.

## Why it matters

Enzyme mechanism groups and drug design teams use these paths to test which step an inhibitor would block, and to rank mechanisms against experimental rate data. On day one, a team would run its proposed mechanism for a target enzyme and see whether the barrier fits the measured rate.

## The benchmark

Status: **needed**.

Reference barriers come from higher-level QM/MM or cluster calculations of enzyme steps that are published or generated with existing codes such as ORCA. Steps are held out by enzyme family. A blind set of steps, generated after the method is frozen, gives the final score. The harness compares barrier heights, the rate of success without guidance, and wall time for each step, on one H100 GPU and one 32-core CPU node.

## What exists today

Nudged-elastic-band and string methods are available in several QM/MM codes, and they work well when the initial path is close to the answer. Automatic search in large protein models is less mature, and many published barriers rely on guided paths. Barrier errors of a few kcal/mol are typical between different setups for the same reaction.

## Where to start

Combine a string or growing-path method with an active-learning loop that uses a cheap semi-empirical QM region for the first pass and a DFT region for refinement. Seed the search with several candidate paths from a conformational sample. Cluster the results and report the lowest-barrier route alongside the alternatives. Validate each step against a fixed reference set.

## What counts

Full credit needs the barrier and success targets on the blind set, with the runtime target on the stated hardware. Partial credit goes to a method that meets the barrier target on a single reaction class, with the success rate reported for all classes.
