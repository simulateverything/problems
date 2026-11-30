---
id: exact-solution-tests-beyond-lcdm-codes
title: Exact-solution test suite for beyond-ΛCDM cosmology codes
short: A shared set of cases with known exact answers that shows whether a code for dark energy or modified gravity gets the basic physics right.
field: cosmology
tags:
- testing
- dark-energy
- modified-gravity
- exact-solutions
- validation
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Code authors and reviewers could check new models quickly, and users would know which codes pass the checks before trusting a result.
target:
- metric: Background expansion from the code, max relative difference against the exact or high-precision reference, for 30 dark energy models with analytic or high-precision solutions
  goal: ≤ 0.01%
- metric: Linear perturbations for the same models, max relative difference in the growth factor against the reference, z = 0 to 10
  goal: ≤ 0.1%
- metric: Full suite run time for one code, one 64-core CPU node
  goal: ≤ 2 h
compute: A CPU cluster or workstation for the reference runs. A few weeks of work for a strong engineer.
starting_points:
- name: CLASS
  url: https://github.com/lesgourg/class_public
  note: A standard code that can be run through the suite as an example.
- name: hi_class
  url: https://github.com/miguelzuma/hi_class_public
  note: A modified-gravity code that can be run through the suite.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Dark energy and modified gravity codes are complicated. A mistake in one term can shift the predictions by an amount that looks plausible, so it is hard to tell a wrong answer from a model that really behaves that way. Exact solutions, where they exist, give a clear answer to check against.

For some dark energy models, the background expansion and simple perturbations have closed forms or can be computed to very high precision. For others, a high-resolution numerical solution serves as the reference. Without a shared set of such cases, each code author builds a private test, and results are hard to compare across codes.

The problem asks for a public suite of cases that covers background and linear perturbations, with reference values for each case and a report format that any code can fill in.

## Why it matters

Authors of dark energy and modified-gravity codes would use the suite on day one to check their code before release. Survey teams would use the reports to pick a code they can trust for each model class.

## The benchmark

Status: **needed**.

Reference values come from exact formulas where they exist, and from a high-precision numerical solution for the other models. The suite cases are fixed before freezing. A held-out set of models is chosen by the benchmark keepers after freezing, and their reference values stay private until codes are scored. The harness compares the background and the growth factor for each code and reports the worst case. Run time is measured on one 64-core CPU node.

## What exists today

Some codes include their own tests, and a few comparisons between codes have been published. A shared public suite with exact references and a blind set is not in common use. The tests that exist usually cover one model class, and results are not always reported in a comparable form.

## Where to start

Start with the constant equation-of-state model, which has closed forms for the background and a known growth factor. Add a time-varying equation of state with a high-precision reference solution. Write a simple harness that reads any code's output in a standard format and prints the error table. Then fix a private set of 30 cases for the blind check.

## What counts

Meets the target if the background, growth and run-time lines all pass. Partial credit for background tests alone, or for the suite covering one model class only.
