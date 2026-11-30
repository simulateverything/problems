---
id: calphad-binary-fit-from-first-principles
title: Automatic CALPHAD model fitting for a binary alloy from first-principles data
short: A tool that turns quantum energies and a few measured points into a complete thermodynamic model of a two-metal system, with no hand tuning of each phase.
field: materials
tags:
- calphad
- thermodynamic-models
- binary-alloys
- dft
- fitting
difficulty: 26
benchmark: needed
status: open
reviewed: false
unlocks: A new binary system could get a usable thermodynamic model in a day, which can then feed phase diagram and process calculations.
target:
- metric: Mean absolute error in the computed phase boundaries against measured liquidus and solidus points for 15 binary systems, not used in fitting
  goal: ≤ 30 K
- metric: Mean absolute error in mixing enthalpy against DFT for 100 ordered and disordered binary structures not used in fitting
  goal: ≤ 20 meV per atom
- metric: Wall time to produce a fitted model for one binary system, one 16-core CPU node
  goal: ≤ 4 h
compute: Roughly 100 small DFT calculations per binary system, a few CPU-hours each, plus a short fit on one node.
starting_points:
- name: pycalphad
  url: https://github.com/pycalphad/pycalphad
  note: Evaluates and checks CALPHAD-style models and phase diagrams from the fitted parameters.
- name: Materials Project
  url: https://materialsproject.org
  note: A source of DFT energies for pure elements and simple binary compounds.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A CALPHAD model describes the free energy of each phase in a mixture, as a function of temperature and composition. These models are the basis of most industrial phase diagrams. Building one for a binary system means choosing a functional form for each phase, fitting its parameters to measured and computed data, and checking that the phases join up correctly. Experts usually do this by hand for each new system.

This problem asks for an automatic procedure that takes the DFT energies of a binary system, a small set of measured phase boundaries, and a standard model form, and returns a fitted thermodynamic model. The model should reproduce measured boundaries for systems that were not used in fitting, and the mixing enthalpies of structures the fit did not see.

The difficulty is choosing how many parameters each phase needs, and keeping the fit from producing spurious miscibility gaps.

## Why it matters

Groups building thermodynamic databases for alloy design need models for many binary systems. On day one they would fit a new system from first-principles data and use it in a phase diagram calculation for the first design study.

## The benchmark

Status: **needed**.

DFT energies with fixed settings come from pure elements, ordered compounds and disordered structures. Measured liquidus and solidus points for 15 binary systems from the literature are used as the external reference, with 15 further systems held back by the benchmark keepers and revealed after the procedure is frozen. The mixing-enthalpy check uses 100 structures generated after the code is frozen. Reference hardware is one 16-core CPU node.

## What exists today

CALPHAD optimisation is supported in several commercial and open tools, and first-principles inputs are increasingly used in published models. Fitting still requires expert decisions about phase models and parameter counts, and automatic fits are rarely tested on held-out systems. A benchmarked, automatic route from DFT to a binary CALPHAD model is not yet standard.

## Where to start

Begin with a simple binary system with a well-known phase diagram. Fit a regular-solution-type model for each phase to its DFT mixing energies, then add the measured boundaries. Check the joined phase diagram in pycalphad for spurious gaps. Add a second parameter per phase where the fit demands it, and use cross-validation to decide. Then repeat on the other binary systems and record which decisions generalise.

## What counts

A solution meets the target if the held-out boundary and mixing-enthalpy goals hold within the time limit, with no spurious miscibility gaps in the held-out systems. Partial credit goes to a procedure that meets the enthalpy goal for binary systems with ordered compounds, or that fits the boundary goal for five held-out systems.
