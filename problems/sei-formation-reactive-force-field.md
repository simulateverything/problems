---
id: sei-formation-reactive-force-field
title: Reactive force field for solid electrolyte interphase formation
short: A model that simulates how the thin protective layer on a battery electrode forms and grows, one chemical reaction at a time.
field: energy
tags:
- sei
- reactive-force-field
- battery-interface
- reaction-network
- molecular-dynamics
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Cell designers could test electrolyte additives and electrode coatings by simulating the layer they produce, instead of by trial and error.
target:
- metric: Barrier heights for the main reduction steps, error against DFT with a stated functional
  goal: ≤ 0.2 eV (MAE)
- metric: Composition of the simulated layer against measured spectroscopy for a standard electrolyte, fraction of major products
  goal: Within 10 percentage points for the top five products
- metric: Time to form a 5 nm layer on a 2,000-atom model, one H100 GPU
  goal: ≤ 48 hours
- metric: Licence and build
  goal: OSI-approved licence, builds from source
compute: Parametrizing the reactive model needs thousands of DFT reaction barriers, run on a CPU cluster over several weeks. Production runs need a GPU node for days.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Includes reactive force field support, and is a common base for new models.
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: An open DFT code for computing reaction barriers and reference energies.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a battery charges for the first time, the electrolyte reacts at the surface of the negative electrode. The products form a thin film called the solid electrolyte interphase, or SEI. This film lets lithium pass but blocks the electrolyte, and its shape and makeup control how long the cell lasts.

The film is built by many chemical reactions that happen in sequence and in parallel, on a surface that changes as it grows. Quantum calculations can check single reactions, but they cannot follow a film that grows over many nanometres and many reaction steps.

The task is to build a reactive model of the electrolyte and electrode that captures the main reactions, so that a simulation can grow an SEI film and produce its thickness and composition in a time that makes design work possible.

## Why it matters

Cell designers want to know which additives and coatings give a thin, stable film. A model that predicts the film from first principles would let them test many options before building any cells.

## The benchmark

Status: **needed**.

Reference data are DFT barriers and reaction energies for a list of reactions chosen by the benchmark keepers, computed with a stated functional. Composition of a standard-electrolyte film is taken from published spectroscopy measurements. A second set of reactions and a second electrolyte are held out, and their reference energies are computed after the model is frozen. The harness grows a film on a fixed 2,000-atom model and reports thickness and composition after the stated time.

## What exists today

Reactive force fields such as ReaxFF have been applied to electrolyte decomposition, but parametrization is hard, and results for surface films are sensitive to choices that are rarely checked against measurements. Quantum calculations of single steps are reasonable. Multi-step film growth has been studied in small models only, and few open codes reproduce a whole film.

## Where to start

Collect the candidate reactions for a standard carbonate electrolyte from the literature and compute their DFT barriers. Fit a reactive model in LAMMPS, starting with the reactions that dominate the first charge. Validate the barriers on reactions the fit has not seen. Then grow a film with kinetic Monte Carlo steps or accelerated dynamics, and compare the composition with spectroscopy.

## What counts

Meets the target if all four lines pass. Partial results earn credit for barriers within 0.2 eV on the held-out reactions, and for a film whose main product ordering matches spectroscopy.
