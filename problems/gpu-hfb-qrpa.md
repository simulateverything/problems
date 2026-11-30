---
id: gpu-hfb-qrpa
title: The whole nuclear chart in QRPA, on GPUs
short: A GPU-accelerated nuclear density functional code with deformed QRPA, fast enough to compute the response of every nucleus in a day.
field: nuclear
tags: [HFB, QRPA, finite-amplitude method, beta decay, GPU]
difficulty: 65
benchmark: needed
status: open
unlocks: Global, consistent tables of beta-decay rates, giant resonances and photo-absorption for r-process and reactor physics, instead of mixing models.
target:
  - metric: Ground states vs reference HFB code, same functional and basis
    goal: Within 10 keV
  - metric: Strength-function centroids vs reference FAM-QRPA code
    goal: Within 0.05 MeV
  - metric: Gamow–Teller and E1 strength for every even–even nucleus between the drip lines (about 2,000)
    goal: ≤ 1,000 GPU-hours in total
  - metric: Licence
    goal: OSI-approved, builds from source
compute: Development on a single GPU. The full-chart run is the target itself, about 1,000 GPU-hours.
starting_points:
  - name: HFBTHO
    url: https://www.sciencedirect.com/science/article/pii/S0010465522002090
    note: The standard axially deformed HFB solver. The natural ground-state reference.
  - name: pnFAM and FAM-QRPA
    url: https://journals.aps.org/prc/abstract/10.1103/PhysRevC.84.041305
    note: The finite-amplitude method turns QRPA into an iterative linear-response problem.
  - name: Sky3D
    url: https://www.sciencedirect.com/science/article/pii/S0010465514000666
    note: 3D time-dependent Skyrme code; a different route to the same response.
proposed_by: simulateverything
added: 2026-12-01
---

## The short version

About 3,000 kinds of atomic nucleus have been seen in a lab. Theory says thousands more can exist. Many of those we will never make, yet they are the ones that decide how gold and uranium are forged when neutron stars collide.

For heavy nuclei, the workhorse theory is nuclear density functional theory. One step, called Hartree–Fock–Bogoliubov (HFB), finds the ground state: the nucleus at rest. A second step, the quasiparticle random-phase approximation (QRPA), describes how it vibrates, absorbs light and beta-decays.

Most nuclei are not spheres. They are squashed or stretched, and QRPA for deformed nuclei is expensive. So global tables of beta-decay rates and resonances still lean on cruder models, or on calculations for a few hundred nuclei at a time. The codes that do it properly were written for CPUs.

This problem asks for a code that does the whole chart, properly, in about a day of a modest GPU allocation.

## Why it matters

r-process simulations, reactor antineutrino spectra and nuclear data evaluations all need the same numbers for thousands of nuclei, computed with one consistent theory. Today they get a patchwork. A fast, open, verified code would make consistent global tables something anyone can regenerate whenever the functional improves.

## The benchmark

Status: **needed**. Nobody has built it yet. The plan:

1. **Correctness.** A fixed list of about 50 nuclei, spherical and deformed, light and heavy. For each, the reference ground state from an established HFB code and reference strength functions from an established FAM-QRPA code, with the functional, pairing and basis pinned in a config file.
2. **Throughput.** The benchmark runs the submission over the full even–even chart on reference hardware and checks a random sample of 100 nuclei against the reference codes.

The final check also includes nuclei drawn at random, hidden until a submission is frozen, so a code can't be tuned to the published list.

Building this benchmark mostly means running existing codes carefully and writing down every input. It is a good first contribution.

## What exists today

Mature CPU codes exist for each piece, and the finite-amplitude method has already made deformed QRPA practical for many nuclei. What is missing is one open code that does HFB and charge-exchange plus like-particle QRPA on GPUs, batched over nuclei, with results that match the established codes.

## Where to start

- **The FAM is GPU-shaped.** It replaces a giant matrix diagonalization with many independent linear solves at different complex frequencies. Those batch naturally.
- **Batch nuclei, not just matrices.** One nucleus rarely fills a GPU. Two hundred do.
- **Watch precision.** Pairing near the drip lines is delicate. Mixed precision is fine for the iterations, not for the final residuals.
- **Match a reference first, then go fast.** A fast code that disagrees with HFBTHO by 200 keV is not a result.

## What counts

A reproduced run that meets all four lines of the target table. Partial results, such as a GPU HFB solver that matches the reference but has no QRPA yet, are credited as steps when verification confirms them.
