---
id: reaction-network-intermediate-discovery
title: Discovering intermediates in a reaction network
short: A method that maps the connected set of molecules and reactions that a starting mixture can reach, to find intermediates nobody listed.
field: chemistry
tags:
- reaction networks
- intermediates
- kinetics
- automation
- reaction discovery
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: A full map of what a reacting mixture can form, with the barriers that control it, would show which intermediates matter before any experiment is run.
target:
- metric: 'Recall: fraction of intermediates in a held-out set of known reaction networks that the method finds, with barriers within 3 kcal/mol of reference values'
  goal: ≥ 80% of intermediates
- metric: Number of quantum energy evaluations per discovered intermediate, held-out networks
  goal: ≤ 100
- metric: Wall time for a network of 10 species built from a set of reactant molecules of up to 12 heavy atoms, one 32-core CPU node
  goal: ≤ 48 h
compute: Several CPU-months to build the enumeration and the test networks. The quantum cost depends on the network size, and most of it goes to barrier checks.
starting_points:
- name: xtb
  url: https://github.com/grimme-lab/xtb
  note: Open semi-empirical code that can screen many species and barriers before quantum checks.
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library for structure handling and for driving the search.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a reacting mixture, a few starting molecules can lead to a large set of intermediates and products. Many of these are short-lived and unknown in advance, and they can control which product forms. Mapping the network by hand is slow, and most published networks cover only the reactions their authors already suspected.

The problem is to build a method that starts from a set of reactant molecules, enumerates the reactions they can undergo, and grows the network of intermediates and barriers until it stops finding new species that are reachable at the conditions chosen. The method must find intermediates that were not listed in advance, and it must be checked on held-out networks with known intermediates.

A reliable network map would tell chemists which intermediates to watch for and which pathways to block.

## Why it matters

Process and combustion chemists need to know which intermediates can form before they set up a reactor or a synthesis. On day one, a team could map a reaction mixture and see which intermediate carries most of the flow, then design an experiment to watch for it.

## The benchmark

Status: **needed**.

Reference networks come from published studies of reacting mixtures, with intermediates and barriers from high-level calculations, collected before the method is frozen. A held-out set of networks is chosen once by the benchmark keepers and kept out of tuning. The harness reports intermediate recall and barrier errors on that set, counts the quantum evaluations, and times one network build on one 32-core node.

## What exists today

Automated network generators exist for gas-phase chemistry and combustion, and they can list thousands of species. They often include many species that do not matter, and their barriers come from cheap methods with large errors. Checking which intermediates are important still needs expert judgment.

## Where to start

Start with a small set of reactant molecules and a known network. Build an enumeration of possible bond changes and a cheap energy screen, then measure how many of the known intermediates are found. Add quantum barrier checks for the species that pass the screen. Track the number of quantum calls and the recall together, so that cost does not hide missed species.

## What counts

A submission meets the target if at least 80% of held-out known intermediates are found with barriers within 3 kcal/mol, at most 100 quantum evaluations are used per intermediate, and a 10-species network is built in 48 hours on one 32-core node. Partial credit goes to a network that recovers most intermediates on one small reactant set and to a clear quantum cost report.
