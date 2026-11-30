---
id: quantum-yield-from-dynamics
title: Quantum yields of photoreactions from simulated trajectories
short: Estimates what fraction of light-excited molecules end up as each product, by running many short simulations and counting where they go.
field: chemistry
tags:
- quantum-yield
- photochemistry
- trajectories
- branching
- dynamics
difficulty: 84
benchmark: needed
status: open
reviewed: false
unlocks: Photochemists could predict which product a light-driven reaction favours, and how efficient it is, before running the reaction in the lab.
target:
- metric: Predicted vs measured quantum yield for held-out photoreactions, mean absolute error in absolute yield
  goal: ≤ 0.1
- metric: Agreement with measured major product for held-out photoreactions
  goal: Correct major product for ≥ 80% of reactions
- metric: Wall time for 1,000 trajectories of a 30-atom molecule, one 64-core CPU node
  goal: ≤ 1 week
compute: Needs thousands of excited-state trajectories, each with many quantum chemistry steps. The cost is set by the excited-state method chosen.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When light excites a molecule, it may react, relax back, or take several routes. The quantum yield is the fraction of excitations that lead to a given outcome. It decides how much product a light-driven process gives and how much energy is wasted.

One way to estimate yields is to run many short simulations from the excited state and count where they end up. The answer depends on details such as the number of trajectories, the rule used to switch between states, and the excited-state energies along the way. Those choices are often tuned by hand for each reaction.

The task is to build a dynamics workflow that predicts yields and product ratios for new reactions without per-reaction tuning, and to show the results match measurements on reactions it was not tuned on.

## Why it matters

Photochemists and teams using light to drive synthesis would use it on day one to compare routes and pick conditions. A yield estimate also tells them early whether a reaction is worth developing.

## The benchmark

Status: **needed**.

Reference data are measured quantum yields and product ratios from published photochemistry, for reactions not used in tuning. The benchmark keepers hold out a set of reactions. The harness reports yield and product errors on the stated node, and checks that results do not change much when the trajectory count is doubled.

## What exists today

Surface-hopping dynamics can give yields and product ratios for small molecules. Results depend on choices such as the number of trajectories and the hopping rule. Few tools handle a new reaction without expert tuning, and yields for larger molecules are rarely checked against measurements.

## Where to start

Begin with a well-studied small photoreaction with known yields. Implement a standard surface-hopping scheme on top of an existing excited-state code. Check that yields converge with trajectory number. Then test a second reaction without changing parameters. Keep a record of every choice made for each reaction.

## What counts

Meets the target if the yield and product lines both hold on held-out reactions, within the stated time on the node. Partial credit goes to a workflow that gets the major product right for most reactions even if the yield error misses target.
