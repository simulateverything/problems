---
id: delayed-neutron-precursor-tool
title: A delayed-neutron precursor model for fission products
short: A tool that lists which fission products emit delayed neutrons, how often, and how quickly, for reactor safety calculations.
field: nuclear
tags:
- fission
- delayed-neutrons
- precursors
- reactor-kinetics
- fission-products
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Reactor groups could derive delayed neutron data for fuels and fission systems that have no standard evaluation, with uncertainty that follows from the yield model.
target:
- metric: Total delayed neutron yield per fission vs measured values for 8 benchmark fissioning systems, relative error
  goal: ≤ 5 %
- metric: Delayed neutron group decay constants vs measured group data for the same systems, mean relative error
  goal: ≤ 15 %
- metric: Time to build precursor tables for 500 fissioning nuclei, one 8-core laptop CPU
  goal: ≤ 30 min
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: Decay chains for a few hundred fission products per system, with yields from a fission yield model. Runs on a laptop in minutes to hours.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most neutrons from fission come out at once, but a small fraction come from fission products that decay later. These delayed neutrons decide how fast a reactor can be controlled. The data are usually given as a few groups, each with a yield and a decay time. Those groups come from measurements on a few fuels. A reactor built with a new fuel needs groups for that fuel too. The ask is an open tool that builds precursor data from fission yields and decay data, with a clear list of what it assumed, and with uncertainty that follows from the inputs. Its results must match measured group constants on the benchmark fuels.

## Why it matters

Reactor kinetics and safety analysts rely on delayed neutron data to set control limits. On day one, a user builds precursor data for a fuel with no standard evaluation, and uses it in a reactor transient model.

## The benchmark

Status: **needed**.

Reference data are measured delayed neutron group constants and total delayed neutron yields from public evaluations, for thermal and fast fission of uranium and plutonium isotopes. Eight systems form a blind, held-out set kept by benchmark keepers. The harness compares yields and group parameters on those systems. It also times the build of tables for 500 nuclei on a laptop CPU.

## What exists today

Standard group constants from evaluations are used in most reactor kinetics work and are good for common fuels. Precursor models built directly from fission product data are less common. The link between fission yields and group parameters is often approximate, and few open tools derive groups from a yield model with uncertainty.

## Where to start

Begin with a short list of fission products that dominate the delayed neutron yield for uranium-235 thermal fission. Use measured decay data and emission probabilities for those products. Fit group decay constants to the sum, then check the fit against a standard evaluation. Add more fission products and more systems one at a time, and track the error after each step.

## What counts

Meeting the target means passing all four lines on the held-out systems. Partial credit goes to a tool that reproduces the total yield for uranium-235 and uranium-238 and that passes the licence line.
