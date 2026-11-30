---
id: packaged-chip-spurious-mode-solver
title: Full-wave mode solver for packaged superconducting chips
short: A simulator that finds unwanted electromagnetic modes in a chip together with its metal box, wire bonds and mounting parts.
field: quantum-tech
tags:
- superconducting
- packaging
- spurious modes
- electromagnetics
- wire bonds
- finite element
difficulty: 78
benchmark: needed
status: open
reviewed: false
unlocks: Packaging engineers could find box modes and bond-wire resonances that hit qubit frequencies, before the chip is cooled and measured.
target:
- metric: Predicted spurious mode frequencies vs measured spectroscopy of held-out packages, relative error
  goal: ≤ 1%
- metric: Predicted mode quality factor vs measured value, log-scale error on held-out packages
  goal: ≤ 0.5 decades
- metric: Wall time for one packaged chip with wire bonds, one H100 GPU
  goal: ≤ 2 h
compute: A single packaged chip run should fit on one GPU node. Validation needs converged runs on a CPU cluster and a set of measured packages.
starting_points:
- name: Palace
  url: https://github.com/awslabs/palace
  note: Open finite-element electromagnetic solver that can compute cavity and box modes of 3D structures.
- name: Elmer FEM
  url: https://www.elmerfem.org
  note: Open finite-element package that can handle the 3D geometry of a package and its metal parts.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A superconducting chip sits inside a metal box that is cooled to a few millikelvin. The box, the mounting parts and the wire bonds that connect the chip to the outside all form electromagnetic structures. These structures have their own resonances, called spurious modes or box modes. If one of them lands near a qubit frequency, it can cause loss, dephasing or unwanted coupling. Many devices lose performance this way, and the cause is often found only after cooldown.

Full-wave simulation of the whole package is the natural tool, but the wire bonds are thin and numerous, and the box is large compared with the wavelength of the qubit. Simplified models miss the bonds, and full models are slow.

The open problem is a simulator that handles the whole package, including bonds and realistic material loss. It needs to find all modes in the qubit band and estimate their quality factors, so that designers can move a mode out of the way before fabrication.

## Why it matters

Teams that build superconducting processors need to know which modes sit near the qubits. A package that is designed with these modes in mind avoids a common and hard-to-diagnose failure. The results guide where bonds go, how the box is shaped and where absorbing material is placed.

## The benchmark

Status: **needed**.

Reference frequencies and quality factors come from spectroscopy of packaged test chips with known geometry, at cryogenic temperature. The held-out set consists of packages with bond layouts and box sizes not used in calibration, and the geometry files are fixed before the solver is run. The harness compares every mode in the qubit band with a measured peak, and reports the relative error in frequency and the log-scale error in quality factor on one H100 GPU.

## What exists today

Full-wave solvers can compute the modes of a box with a chip inside, and some workflows include wire bonds as thin metal rods. The results are useful but often need manual meshing, and bond models are usually simplified. Runs on a full package commonly take many hours on a CPU cluster, and the match to measured spectroscopy is typically good for the lowest modes and less reliable for the higher ones. A fast and tested open workflow for the whole package is not yet common.

## Where to start

Start with a single empty box and a single chip, and check the modes against an analytic box. Add one bond at a time and check each step against a measured package. Use an automatic mesher that refines around the bonds, and use a mode solver that targets only the qubit band. Calibrate the surface loss on one set of packages and keep another set for the final test.

## What counts

Meets the target when all three lines are met on held-out packages. Partial credit is given for a solver that finds the lowest modes within the frequency line but misses the higher ones, or for one that meets the speed line on a simplified package without bonds.
