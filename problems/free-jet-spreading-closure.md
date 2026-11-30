---
id: free-jet-spreading-closure
title: A cheap turbulence model for how jets spread and mix
short: A simple model that predicts how fast a jet of fluid widens and slows, matching detailed simulations of round and plane jets.
field: fluids
tags:
- rans
- jets
- turbulence
- mixing
- closure
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Mixing and spray designers could screen nozzles and vents quickly, knowing that the jet width and centreline speed come out right without tuning each case by hand.
target:
- metric: Centreline velocity decay and spreading rate of a round free jet, against published direct numerical simulation (DNS) data at matching Reynolds number
  goal: within 3% of the DNS values
- metric: Mean velocity profile error for a round jet and a plane jet, against published DNS data
  goal: ≤ 5% RMS over the profile
- metric: Wall time for a steady axisymmetric jet case of 10^5 cells, one 8-core CPU node
  goal: ≤ 5 min
compute: Several weeks of work on a laptop or one 8-core CPU node. Each test case is a steady axisymmetric or 2D run.
starting_points:
- name: OpenFOAM
  url: https://www.openfoam.com
  note: An open CFD code with standard two-equation models, a practical base for testing a new jet closure.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A jet is a stream of fluid pushed into a larger body of fluid. Exhaust plumes, fuel sprays, ventilation outlets and chemical mixers all rely on jets. The key facts are how far the jet widens and how fast its centre slows as it moves downstream. Those two numbers set how much air or fluid the jet pulls in, and so how well it mixes.

The standard two-equation turbulence models were mostly tuned on wall-bounded flows. In free jets they tend to spread the flow too much or too little, and the error depends on the jet type. A common fix changes one model constant, but it is a patch for specific cases.

The task is to build a closure that predicts the spreading and centreline decay of both round and plane free jets using one set of constants. It should match detailed reference simulations without per-case tuning and run in seconds on a desktop.

## Why it matters

Ventilation and HVAC designers, combustion engineers and chemical mixer designers would use it on day one to choose nozzle sizes and spacing. A model that gets jet width right cheaply saves them full simulations for each candidate design.

## The benchmark

Status: **needed**.

Reference data come from published direct numerical simulations of round and plane free jets at several Reynolds numbers. A subset of Reynolds numbers is held out. The benchmark keeps those cases blind and runs them only after the model is frozen. The harness reports centreline decay, spreading rate and profile error. Speed is measured on one 8-core CPU node.

## What exists today

Standard two-equation models are widely used for jets and typically over-predict spreading in round jets. Known corrections help one jet type at the cost of another, and the best ones are not built into most open codes. A single closure that handles both round and plane jets with fixed constants is not established.

## Where to start

Begin with the standard k-epsilon and k-omega models as baselines in OpenFOAM. Add a jet-aware correction, such as a term that depends on the local ratio of shear to strain, and fit its constants on round-jet data only. Then test on plane jets. Keep a few Reynolds numbers out of the fit and report errors on them without changing the constants.

## What counts

Matching the spreading rate and centreline decay within the target on the blind cases counts as full success. Partial credit goes to a model that matches round jets alone, or one that beats the baseline on plane-jet profiles.
