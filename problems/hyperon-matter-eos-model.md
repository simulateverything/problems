---
id: hyperon-matter-eos-model
title: A dense-matter model with hyperons and consistent strange particles
short: A model of neutron star matter that includes strange particles, with a clear test of whether it still supports the heaviest observed neutron stars.
field: nuclear
tags:
- hyperons
- neutron-stars
- equation-of-state
- dense-matter
- strangeness
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Neutron star researchers could test whether strange particles appear in the cores of real stars, with a model that matches laboratory hypernuclear data and the largest measured neutron star masses.
target:
- metric: Maximum mass of a neutron star vs the largest measured neutron star mass in a blind list of 5 observed pulsars, pass if the model's maximum mass is above all of them
  goal: pass
- metric: Hypernuclear binding energies vs measured values for 20 benchmark hypernuclei, mean absolute error
  goal: ≤ 0.5 MeV
- metric: Radius of a 1.4 solar mass star vs the reference inference from observations, absolute error
  goal: ≤ 1 km
- metric: Wall time for an equation of state and its mass-radius curve, one 8-core CPU node
  goal: ≤ 1 h
compute: A many-body calculation of the composition and energy of matter with several baryon species, followed by a mass-radius sequence. A few hours on a CPU node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

At the densest points in a neutron star's core, neutrons may be joined by heavier particles called hyperons. These particles can soften the pressure, which would make the star smaller for a given mass. The largest observed neutron stars are heavy enough to put that softening under pressure. The effect depends on forces between hyperons and nucleons, which are poorly known. The ask is an open model that includes hyperons, is fitted to hypernuclear data, and still supports the largest measured masses. It must be tested on held-out hypernuclei and on a blind list of heavy stars.

## Why it matters

Nuclear physicists and neutron star modellers want to know whether hyperons exist in real stars. On day one, a user runs the model with their own hyperon forces and checks whether the heaviest pulsars are still allowed.

## The benchmark

Status: **needed**.

Reference values come from measured hypernuclear binding energies, and from measured masses of neutron stars and radius inferences from observations. Twenty benchmark hypernuclei and five pulsars form a blind, held-out set kept by benchmark keepers, and the author does not see their values. The harness checks binding energies, the pass test on the heaviest stars and the radius line.

## What exists today

Models with hyperons have been computed for many years, and several can support the largest observed masses only if the hyperon forces are tuned. Many models predict a softer equation of state, and some are ruled out by the heaviest stars. Consistent fits to hypernuclear data and to neutron star masses at the same time remain difficult.

## Where to start

Begin with nucleons only and check the maximum mass for one standard model. Add the lightest hyperon with forces fitted to a few hypernuclei. Test the maximum mass against the heaviest pulsar in the public list. Then add the other hyperons and the blind hypernuclei. Keep the force parameters in a file that a user can change.

## What counts

Meeting the target means passing all four lines on the blind hypernuclei and pulsars. Partial credit goes to a model that fits the hypernuclei within 1 MeV on average and passes the maximum mass test for the heaviest pulsar.
