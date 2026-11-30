---
id: coherent-scattering-form-factors-nuclei
title: Nuclear form factors for coherent neutrino scattering on any nucleus
short: Neutrinos can scatter off a whole nucleus at once, and this tool computes how that depends on the nuclear shape for many target materials.
field: particle
tags:
- coherent scattering
- form factor
- nuclear structure
- neutrino
- detector
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Coherent neutrino scattering experiments could predict their rates for any target material, which would let them choose targets and check the Standard Model prediction more precisely.
target:
- metric: Agreement of the predicted nuclear form factor with the measured charge distribution of the nucleus, on 50 fresh nuclei from public electron-scattering data, measured as the root-mean-square difference in the form factor
  goal: ≤ 2 %
- metric: Agreement of the predicted coherent cross section with a reference Hartree-Fock calculation for 20 nuclei, measured as the mean relative difference
  goal: ≤ 3 %
- metric: Wall time for the cross section of 100 nuclei over an energy grid, one 64-core CPU node
  goal: ≤ 1 min
compute: A workstation, public charge-density data for nuclei, and a Hartree-Fock reference code. An attempt is a few months of work.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a neutrino scatters off a nucleus without changing it, all the nucleons can contribute together. This coherent scattering is much larger than scattering off a single nucleon, but only if the neutrino wavelength is long enough to see the whole nucleus. The size of the effect depends on the nuclear form factor, which describes how the nucleon distribution spreads in space.

The form factor is well measured for a few nuclei by electron scattering, but detectors use many different materials. For most of these, the charge and neutron distributions are not measured directly, and the form factor has to come from a model. The neutron distribution matters most, because it is hard to measure, and it controls the size of the cross section.

The task is to build a tool that gives the nuclear form factor for any nucleus of interest, with a stated accuracy, and that agrees with measured charge distributions and with a Hartree-Fock reference on fresh nuclei.

## Why it matters

Experimentalists designing coherent neutrino detectors need the cross section for each candidate target material. On day one, a group could enter a list of materials and compare the predicted rates for each.

## The benchmark

Status: **needed**.

The reference is the measured charge distribution of nuclei from public electron-scattering data, and a Hartree-Fock calculation for 20 nuclei. Fifty fresh nuclei are chosen after the tool is frozen, so the tool cannot be tuned to them. The harness reports the form factor and the cross section against these references.

Timing is measured on one 64-core CPU node for 100 nuclei.

## What exists today

Standard form factor parameterisations, such as the Helm form, are used in coherent scattering analyses and give good agreement for many nuclei. They are less accurate for nuclei with unusual neutron distributions, and the neutron distribution itself has large uncertainties. A tool that is accurate across many nuclei and is checked against Hartree-Fock results is not yet standard.

## Where to start

Implement the standard parameterisation, and check it against the measured charge distributions for a few nuclei. Then compare it with a Hartree-Fock calculation, and find the nuclei where it fails. Try a more flexible parameterisation with the neutron distribution fixed by the Hartree-Fock results. Test on the fresh nuclei after the tool is frozen.

## What counts

A solution meets the target if its form factor and cross section agree with the references within the stated margins, and it meets the timing goal. Partial credit is given for a tool that meets the form factor goal for nuclei with measured charge distributions, with the rest reported.
