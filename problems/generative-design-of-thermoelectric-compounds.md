---
id: generative-design-of-thermoelectric-compounds
title: Inverse design of thermoelectric compounds with high figure of merit
short: A model that proposes new compounds that turn heat into electricity well, judged by an estimate of how efficiently their electrons carry current and heat.
field: materials
tags:
- thermoelectric
- transport
- inverse-design
- generative-models
- energy-materials
difficulty: 78
benchmark: needed
status: open
reviewed: false
unlocks: Energy researchers could search for thermoelectric materials among new compounds, not only the ones already known, and rank them before any synthesis.
target:
- metric: Thermoelectric figure of merit of held-out compounds against measured values from published studies
  goal: Correct ranking of ≥ 70 % of pairs
- metric: Stability of proposed compounds against a trusted reference energy method, on a held-out set
  goal: ≥ 30 % stable
- metric: Wall time for the transport estimate of one proposed compound, one H100 GPU
  goal: ≤ 12 hours
compute: A GPU cluster for the band and transport calculations on each proposal. The transport step is the costly one, and it scales with the number of k-points.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A thermoelectric material turns a temperature difference into an electric voltage, which can recover waste heat. Its quality depends on how well it conducts electricity while blocking heat, and that depends on the band structure and on how electrons and phonons scatter. Few materials meet the needs, and the best ones have been found largely by trial.

A generative model could propose new compounds, and a transport estimate could rank them. The estimate needs the band structure, the electron scattering and the lattice heat flow. Each part is costly, and the usual approximations can change the ranking, so a poor estimate can send a team after the wrong compounds.

The ask is a generative model that proposes new compounds for thermoelectric use, scored by an estimate of the figure of merit, with checks on held-out compounds against measured values and a stability filter.

## Why it matters

Researchers developing waste-heat recovery and cooling devices would use it on day one. They would generate proposals, rank them by the estimate, and choose a short list for synthesis and measurement.

## The benchmark

Status: **needed**.

Reference data are measured thermoelectric figures of merit from published studies of known compounds, and stability energies from a trusted electronic structure reference method. The benchmark keepers hold back a held-out set of compounds with their measured values, which is not released. The harness reports the ranking accuracy and the stable fraction on this set, and times one transport estimate on one H100 GPU.

## What exists today

High-throughput transport estimates from band structures exist for many compounds, and they are used to screen thermoelectric candidates. Their accuracy depends on the scattering model and on how the lattice heat flow is treated, and results often differ between groups. Generative models for thermoelectrics are early, and few are checked on held-out compounds against measured values.

## Where to start

Compute the transport estimate for a set of known thermoelectric compounds with a standard workflow, and compare the ranking with measured figures of merit. Use an open generative model to propose compounds, and filter them by stability. Test the estimate on a held-out family, and report which parts of the estimate drive the error. Keep the scattering model fixed during the test.

## What counts

Meeting the target needs the ranking accuracy, the stable fraction and the run time together. Partial results are a transport estimate that ranks known compounds correctly for most pairs, and a stability filter that keeps most proposals in the stable set.
