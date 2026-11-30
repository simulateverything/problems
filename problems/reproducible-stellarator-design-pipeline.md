---
id: reproducible-stellarator-design-pipeline
title: Open pipeline from target shape to stellarator coil set
short: A single open workflow that takes a target plasma shape and returns coils, so published stellarator designs can be reproduced from scratch.
field: plasma
tags:
- reproducibility
- stellarator
- workflow
- coil design
- open source
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Published stellarator results could be rebuilt and checked by anyone, so new designs start from solid ground.
target:
- metric: Field error of the recovered coil set vs the published value, for published cases
  goal: Within a factor of 2
- metric: Full pipeline run from a clean install on a fresh machine, pass/fail
  goal: Runs end to end
- metric: Wall time for one published case, one 16-core CPU node
  goal: ≤ 4 hours
compute: Rebuilding one published case takes a few hours on a CPU node. Most of the work is software engineering and careful checking.
starting_points:
- name: STELLOPT
  url: https://github.com/PrincetonUniversity/STELLOPT
  note: Long-running open stellarator optimization suite, a strong base for a reproducible workflow.
- name: SIMSOPT
  url: https://github.com/hiddenSymmetries/simsopt
  note: Open Python coil and field optimization toolkit to wrap in the pipeline.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many stellarator designs are published as a shape and a coil set, but the steps that turned one into the other are rarely shared in a form others can run. Researchers repeat the work from notes, and small differences in settings change the result. A design that cannot be rebuilt cannot be trusted or improved.

The missing piece is a pipeline: a single workflow that takes a target shape, runs each step with fixed settings, and writes a record of every choice. It should reproduce the published coil sets within a known tolerance on a fresh machine.

This problem asks for that pipeline. It must be open, it must run from a clean install, and it must rebuild published cases to within the stated tolerance.

## Why it matters

Stellarator groups and reviewers would use the pipeline to check published results and to start new designs from a known baseline. On day one, a student would rebuild a published coil set and then change one setting to see its effect.

## The benchmark

Status: **needed**.

Reference data are published target shapes and the coil sets reported for them, along with the settings the authors gave. A separate set of target shapes is generated with a fixed seed after the pipeline is frozen, and the pipeline's output is compared with an independent run of the same setup. The harness checks that a clean install reproduces every published case.

The harness reports field error, pass or fail on a clean install, and wall time on one 16-core CPU node.

## What exists today

STELLOPT and SIMSOPT can each optimize stellarator coils, and both are open. Reproducing a published design still usually needs the authors' scripts, and those are often not shared. Honest status: the tools exist, but a single documented pipeline that rebuilds published designs from a clean install is not standard.

## Where to start

Pick three published stellarator cases with enough detail to rebuild, and write each step as a script with its settings in a file. Run the chain from a clean install in a container, and compare each output with the published value. Record every version and seed. Once three cases pass, add the held-out target shapes and publish the full setup.

## What counts

A pipeline that rebuilds all published cases within the factor-of-2 target and runs end to end from a clean install meets the goal. Partial credit goes to a pipeline that rebuilds some published cases, or that runs end to end but not from a clean install.
