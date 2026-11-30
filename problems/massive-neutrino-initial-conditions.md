---
id: massive-neutrino-initial-conditions
title: Initial conditions with massive neutrinos at correct velocities
short: A way to set up starting states that include neutrinos, which move fast and need their own velocities, so their effect on clustering is right from the start.
field: cosmology
tags:
- initial-conditions
- neutrinos
- massive-neutrinos
- n-body
- cosmology
difficulty: 44
benchmark: needed
status: open
reviewed: false
unlocks: Surveys that measure the mass of neutrinos could check their models against simulations that treat neutrinos correctly.
target:
- metric: Neutrino density field at the start of the run vs the linear-theory prediction, k below 0.5 (h/Mpc), measured on one 64-core CPU node
  goal: ≤ 1%
- metric: Total matter power spectrum at z = 0 vs a reference run with particle neutrinos treated by a validated code, measured on one 64-core CPU node
  goal: ≤ 1% at k below 0.5 (h/Mpc)
- metric: Time to build initial conditions with neutrino particles for 1024³ particles, one 64-core CPU node
  goal: ≤ 15 min
compute: A CPU node for the set-up and a larger allocation for the reference runs. Each neutrino mass setting needs its own starting states.
starting_points:
- name: nbodykit
  url: https://github.com/bccp/nbodykit
  note: Python toolkit for building and measuring cosmological fields, useful for checking neutrino spectra.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Neutrinos have a small mass, so they move quickly at early times and do not clump like cold dark matter. This makes their effect on the matter spectrum a few percent on small scales. A starting state that treats neutrinos as cold dark matter gives the wrong growth and the wrong velocities.

Setting up neutrinos correctly means giving them a velocity distribution that depends on their mass and on the time of the start. Their density field must also follow the linear theory that describes them. Errors in this set-up are hard to see in the final spectrum, because they are mixed with other effects.

The ask: an initial conditions method for simulations with massive neutrinos that sets their velocities and density correctly, and gives a z = 0 spectrum that matches a validated reference.

## Why it matters

Groups measuring neutrino mass from surveys need simulations that treat neutrinos correctly. On day one, a team would build a set of starting states for several neutrino masses and check the spectra against their analysis.

## The benchmark

Status: **needed**.

The reference is a validated code run with neutrino particles on the same initial conditions, using seeds chosen after the method is frozen. The linear-theory prediction comes from a standard Boltzmann code. The harness reports the neutrino density error at the start, the z = 0 spectrum error below 0.5 h/Mpc, and the set-up time for 1024³ particles, all on the stated hardware.

## What exists today

Several cosmology codes support massive neutrinos, using either particles or linear treatments. Many production runs use simplified set-ups that match the linear growth on large scales but not the velocities at the start. The effect of these simplifications on small-scale spectra is reported in some papers, but not in a common benchmark. Few tools are packaged for general use.

## Where to start

Start with the linear-theory neutrino density and velocity at the starting redshift, and check the field against a Boltzmann code. Build the particle set-up with the correct velocity spread for each neutrino mass. Run short tests to check that the total spectrum grows correctly. Then compare with a reference run at z = 0 and find where the error is largest. Record the set-up time for the largest box that fits.

## What counts

A solution meets the target when the neutrino density, spectrum and time lines are all met. Partial credit goes to a set-up that meets the density line for one neutrino mass, or one that meets the spectrum line for a single starting redshift.
