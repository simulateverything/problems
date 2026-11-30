---
id: swirl-flow-algebraic-stress-closure
title: A RANS turbulence model that handles swirling flows
short: A cheap model of the averaged effect of turbulence, built to predict swirling flows where standard models often fail.
field: fluids
tags:
- rans
- turbulence
- swirl
- reynolds-stress
- closure
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Engineers could size swirl burners, cyclone separators and draft tubes in minutes on a laptop, with some trust in the swirl strength the model predicts.
target:
- metric: Mean axial and swirl velocity profiles, error against measured laser-Doppler data for swirling pipe flows at several swirl levels
  goal: ≤ 5% of local velocity, RMS over the profile
- metric: Swirl number at which vortex breakdown starts, against measured data for a confined swirling jet
  goal: within 0.05 of the measured value
- metric: Wall time for a steady axisymmetric case of 10^5 cells, one 8-core CPU node
  goal: ≤ 2 min
compute: A few weeks of engineering time on a laptop or one 8-core CPU node. Each test is a steady 2D or axisymmetric run that finishes in minutes.
starting_points:
- name: OpenFOAM
  url: https://www.openfoam.com
  note: A widely used open CFD code with standard RANS models, a good base for adding a new closure.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most engineering flows are turbulent, and engineers rarely simulate the turbulence directly. Instead they use RANS models, which solve for the averaged flow and model the averaged effect of the small eddies. The simplest of these, the two-equation models, are cheap and robust. They are also poor at swirl. When a flow spins hard, as it does in burners, cyclone separators and the draft tubes under hydro turbines, the simple models under-predict how the swirl decays and misplace the point where the flow breaks down into a recirculating bubble.

Full Reynolds-stress models track each stress component separately and do better, but they cost more and are harder to keep stable. An explicit algebraic form sits in between. It writes the stresses as simple functions of the local mean flow and needs no extra transport equations.

The task is to build such an algebraic closure with a swirl-aware correction that stays accurate across several swirl levels. It should be fitted on a training set of swirl numbers and then tested on cases it has not seen.

## Why it matters

Burner designers, cyclone and separator engineers, and hydro-turbine teams all depend on swirl predictions. On day one they would use a faster model to screen geometries before running a costly full simulation on the best few.

## The benchmark

Status: **needed**.

Reference data come from published laboratory measurements of swirling pipe flows and confined swirling jets. The benchmark keeps a set of swirl levels held out. Those cases are not released to developers and are run by the benchmark keepers after the code is frozen. The harness reports profile error on the hidden pipe flows and breakdown-onset error on the hidden jets. Speed is measured on one 8-core CPU node.

## What exists today

Two-equation models such as k-epsilon and k-omega are cheap and stable, but they misjudge strong swirl. Full Reynolds-stress transport models do better but cost more and can be fragile on skewed meshes. Several explicit algebraic forms exist and capture part of the swirl effect, but they are usually tuned to one flow and seldom checked on a blind set.

## Where to start

Start from an explicit algebraic Reynolds-stress form with a swirl-dependent correction, implemented as a plug-in model in OpenFOAM. Run the swirling pipe and confined-jet cases with the default k-omega model as a baseline. Fit only the new constants on a training set of swirl levels, and keep a separate test set of swirl levels unseen until the final run. Check that the solver converges on a skewed mesh.

## What counts

Meeting the velocity-profile and breakdown targets on the hidden cases counts as full success. Partial credit goes to a model that beats k-epsilon on the pipe-flow profiles, or one that converges on the 10^5-cell case.
