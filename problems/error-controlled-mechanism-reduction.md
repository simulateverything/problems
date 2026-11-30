---
id: error-controlled-mechanism-reduction
title: Error-controlled reduction of large combustion mechanisms
short: Shrinks a huge flame chemistry model to a small one that still matches the full model's predictions to a stated error, so that flame simulations become affordable.
field: chemistry
tags:
- combustion
- mechanism-reduction
- kinetics
- flames
- error-control
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Engineers could run flame simulations with detailed chemistry in engine and burner design, rather than relying on crude models that skip most of the chemistry.
target:
- metric: Maximum relative error in ignition delay vs the full mechanism, held-out conditions, after reduction
  goal: ≤ 10%
- metric: Maximum relative error in laminar flame speed vs the full mechanism, held-out conditions
  goal: ≤ 5%
- metric: Reduction of the number of species vs the full mechanism, for a 300-species fuel mechanism
  goal: ≥ 5× fewer species, with the targets above met
compute: A reduction run needs many simulations of the full mechanism over the target conditions. That takes hours to days on a CPU cluster, and then it is cheap to use.
starting_points:
- name: Cantera
  url: https://github.com/Cantera/cantera
  note: Open-source chemical kinetics toolkit for running mechanisms and flame calculations.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Modern fuel mechanisms can have thousands of species and tens of thousands of reactions. Each flame simulation with the full set is slow, and in a three-dimensional engine model it is out of reach. Smaller mechanisms are used instead, but they are often built by hand, and their error is not known for conditions outside the range they were tested on.

Reduction removes species and reactions that matter little for a chosen set of targets. Done carefully, it gives a model that is small and has a stated error. Done carelessly, it can miss a key pathway at a condition that was not tested.

The task is to build a reduction tool with an error control that guarantees a stated accuracy for chosen targets, and to show that it holds on held-out conditions.

## Why it matters

Combustion engineers and gas-turbine designers would use it on day one to run flame and ignition simulations in models that include detailed chemistry. Research groups would use it to test ideas about the full mechanism faster.

## The benchmark

Status: **needed**.

Reference data are measured ignition delays from published shock-tube and rapid-compression experiments, and measured laminar flame speeds from published flame studies. The benchmark keepers hold out a set of conditions that were not used in the reduction. Errors are measured against the full mechanism run on the same conditions. The harness reports the errors and the size reduction.

## What exists today

Several reduction methods exist, including sensitivity-based and graph-based approaches, and they are used in research and industry. Their error control is often checked only over a limited range. Automatic error control across a wide range of conditions is an active area, and few tools guarantee a stated error on conditions held out from the reduction.

## Where to start

Start with a small fuel mechanism where the full model runs quickly. Compute sensitivities for ignition delay over a grid of conditions, and remove species that are not needed for a chosen error. Test the reduced model against the full one on conditions held out from the grid. Then add flame speed as a target. Record the error at each step of the reduction.

## What counts

Meets the target if the ignition, flame speed and size lines all hold on held-out conditions. Partial credit goes to a reduction that meets the ignition target for a stated set of conditions, with the set named.
