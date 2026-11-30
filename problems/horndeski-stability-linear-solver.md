---
id: horndeski-stability-linear-solver
title: General linear solver for Horndeski dark energy with stability checks
short: A solver for a broad family of modified-gravity theories that also reports whether each model is physically stable.
field: cosmology
tags:
- horndeski
- modified-gravity
- stability
- linear-perturbations
- effective-field-theory
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: A survey could check a whole family of gravity theories against data in one run, and the stability check would rule out models that look fine on paper but break down.
target:
- metric: Max relative difference in C_ℓ^TT, C_ℓ^φφ and the linear matter power spectrum against a reference solver, over the test set of Horndeski models, ℓ ≤ 2500
  goal: ≤ 0.2%
- metric: 'Stability check: fraction of models in a blind set of 500 where the solver''s stability flags disagree with a reference analysis of no-ghost and no-gradient conditions'
  goal: '0'
- metric: Wall time for one model as a fraction of the reference, one 64-core CPU node
  goal: ≤ 1.5
compute: CPU work with an existing reference code. Requires theory expertise to derive and check the stability conditions. A year for a strong team.
starting_points:
- name: hi_class
  url: https://github.com/miguelzuma/hi_class_public
  note: Implements a broad class of modified-gravity models, a useful base.
- name: CLASS
  url: https://github.com/lesgourg/class_public
  note: The standard solver whose ΛCDM output is the baseline check.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many modified-gravity theories can be written as a single family, called Horndeski theory, with a few functions that set how the scalar field couples to gravity. Writing a solver for the whole family, rather than one model at a time, lets a survey test many theories at once.

Not every point in the family is physical. Some choices produce ghosts, which carry negative energy, or give sound speeds above the speed of light. A solver that does not check these conditions can return a sharp answer for a model that cannot exist. Checking the conditions requires care at each time step, and some models pass the check only in narrow regions.

The problem asks for a general linear solver for this family, with spectra accurate to the stated level, and with an automatic stability check whose flags agree with an independent analysis.

## Why it matters

Theorists building gravity models and survey teams testing them against data would use it on day one. The stability check tells them which models are worth fitting at all.

## The benchmark

Status: **needed**.

Reference spectra come from a high-precision solver for a set of Horndeski models chosen before freezing. A blind set of 500 models is drawn by the benchmark keepers after freezing, and each is labelled stable or unstable by an independent analysis of the no-ghost and no-gradient conditions. The harness compares spectra on the test set and counts disagreements in the stability flags. Timings are measured on one 64-core CPU node.

## What exists today

hi_class and EFTCAMB-type codes solve for a large class of Horndeski-like models and include checks for some stability conditions. These checks are not always applied in every mode or at every time, and the users have to know to look for them. A solver that gives both an accurate spectrum and a complete, checked stability flag across the family is not yet standard.

## Where to start

Start from a single well-studied Horndeski model with a known reference, and reproduce its spectra in a general solver. Then derive the no-ghost and no-gradient conditions for the general family, and check them at each time step. Test the flag on a set of hand-constructed models with known outcomes. Extend the check to the full blind-set procedure once the simpler cases agree.

## What counts

Meets the target if all three lines pass on the blind set. Partial credit for accurate spectra with the stability check covering part of the family, or for correct stability flags with spectra accurate for ΛCDM-like models only.
