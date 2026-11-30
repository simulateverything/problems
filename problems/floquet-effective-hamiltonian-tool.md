---
id: floquet-effective-hamiltonian-tool
title: A Floquet design tool for light-driven electron bands
short: A tool that predicts how a periodic light field reshapes electron bands, fast enough to scan many drive settings.
field: quantum-matter
tags:
- floquet
- driven materials
- effective hamiltonian
- light-matter
- band structure
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could pick a laser pulse on a computer before they go to the lab, and see which band changes it will cause.
target:
- metric: Quasienergy bands vs full time-dependent evolution of the same drive, tight-binding models, max band error
  goal: ≤ 1 meV across the Brillouin zone
- metric: Wall time to scan 500 drive settings for a 2D lattice, one 64-core CPU node
  goal: ≤ 30 min
- metric: 'Validity range: drive frequency above which the effective model must match the full evolution'
  goal: Stated and tested on at least three lattice models
compute: A small set of time-evolution runs on a lattice to check against, then many fast evaluations of an effective Hamiltonian. A few CPU cores for the checks and one node for scans.
starting_points:
- name: QuTiP
  url: https://qutip.org
  note: Open Python tools for driven quantum systems and time evolution, useful for reference runs on small models.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When light shines on a crystal at a steady rate, the electron bands can shift and split. Theorists call the new, averaged bands Floquet bands. They are a useful way to think about light-driven materials, but getting them right for a real lattice is hard. The usual shortcut, an averaged or high-frequency expansion, works only when the light is fast compared with the electrons. Many experiments use drives that do not meet that condition.

The task is a tool that builds the effective band picture for a driven lattice model and says when it can be trusted. It should work outside the high-frequency limit. For each drive, it should return the quasienergy bands and a clear measure of how far they are from the true long-time dynamics.

The tool must handle several lattice families, including models with spin-orbit coupling and with electron-electron interaction treated at mean-field level. It should report where the effective model fails, instead of hiding that failure in a smooth curve.

## Why it matters

Experimental groups who drive materials with terahertz or infrared pulses use this kind of picture to choose a pulse and to name the band changes they expect. A reliable scanner would let them screen many pulse shapes and frequencies on a workstation, then bring only the best candidates to the lab.

## The benchmark

Status: **needed**.

Reference data comes from direct time evolution of the same tight-binding Hamiltonian under the same periodic drive, run with a trusted time-stepping code on small lattices. The benchmark adds fresh drive parameters, chosen after the tool is frozen, and compares band positions on a dense grid of momenta. A second set of models is held back and used only for the final check. The harness reports the worst band error and the fraction of settings where the tool flags a failure correctly.

## What exists today

High-frequency expansions and Floquet-Magnus style methods are standard and give good answers when the drive is fast. Full time evolution is accurate but costs far more per setting, and it does not produce bands directly. Gaps remain for intermediate drive frequencies and for interacting electrons, where mean-field pictures are often the only cheap option and their error is hard to estimate.

## Where to start

- Begin with a non-interacting one-band or two-band model, where full time evolution is cheap and gives an exact reference.
- Compare a Floquet-Magnus expansion with the reference, and find the drive frequency where it breaks.
- Add a method that works beyond that point, such as a Floquet-space diagonalization with enough harmonics, and check its convergence in harmonics.
- Only after that, move to models with interactions, using a mean-field or time-dependent Hartree-Fock reference.

## What counts

Meeting the band-error target on the held-out models earns full credit. A tool that gives correct bands in the high-frequency regime and flags the rest earns partial credit.
