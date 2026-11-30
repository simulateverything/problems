---
id: transition-state-search-induced-fit
title: Transition states in enzymes that relax the protein as they go
short: A method that finds the transition state of an enzyme reaction while letting the protein adjust its shape, as it would in life.
field: biology
tags:
- transition states
- induced fit
- qm/mm
- enzymes
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Enzyme studies could stop assuming a rigid protein, and see how the protein's own shifts lower or raise the barrier.
target:
- metric: Transition-state energy against a reference QM/MM study with a fully relaxed protein, held-out enzyme reactions
  goal: ≤ 1.5 kcal/mol error
- metric: Fraction of held-out reactions where the search converges to a single transition state with one imaginary frequency
  goal: ≥ 90%
- metric: Wall time per reaction with a 150-atom quantum region, one H100 GPU plus one 32-core CPU node
  goal: ≤ 24 h
compute: Development needs thousands of QM/MM optimisations and frequency checks. A single transition state search should take about a day on a modest cluster.
starting_points:
- name: CP2K
  url: https://www.cp2k.org
  note: Open code with QM/MM and geometry optimisation tools.
- name: ORCA
  url: https://www.faccts.de/orca
  note: Quantum chemistry package with transition state search tools, used for reference calculations.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A transition state is the top of the energy hill that a reaction must climb. Locating it in an enzyme is hard because the protein around the reaction is not fixed. It moves a little as the bonds change, and those movements can lower or raise the barrier. Most studies optimise the quantum region with the protein held still, which can misstate the barrier.

Finding a transition state means searching for a saddle point, which is a point that is a minimum in all directions except one. Doing that in a large system is slow, and the search can converge to a point that is not the right saddle, or to a shape the protein cannot reach. Checking the answer needs a frequency calculation, which is expensive for a whole QM/MM system.

The problem asks for a method that finds the transition state of an enzyme reaction with the protein relaxing around it, and confirms that it is the correct saddle point. It should be efficient enough for a set of reactions, and it should report how much the protein's response changes the barrier.

## Why it matters

Mechanistic enzymology groups and drug design teams compare barriers across mutants, and the protein's response is often the difference between them. On day one, a team would run the method on a mutant series and see which mutants change the barrier through the protein, not the reaction itself.

## The benchmark

Status: **needed**.

Reference energies come from QM/MM calculations with a fully relaxed protein on enzyme reactions, generated with an open code such as CP2K. Reactions are held out by enzyme family, and a blind set generated after the method is frozen gives the final score. The harness reports transition-state energy error, the rate of correct saddle points confirmed by frequency analysis, and wall time on one H100 GPU and one 32-core CPU node.

## What exists today

Saddle point searches in QM/MM are available in several codes, and they work well for small reactive cores with the protein fixed. Relaxing the protein during the search is possible but costly, and it is rarely done in published studies. Frequency checks are often skipped or done on the core only, which can hide errors.

## Where to start

Use a dimer or string method for the saddle search, coupled to a relaxation of the protein atoms near the reaction. Start from a set of candidate paths and keep only saddles that pass the full frequency check. Compare energies with and without protein relaxation to report the induced-fit effect. Validate against the reference set before any scale-up.

## What counts

Full credit needs the energy, convergence and runtime targets on the blind set. Partial credit goes to a search that meets the energy target on one enzyme family and reports the induced-fit effect for the rest.
