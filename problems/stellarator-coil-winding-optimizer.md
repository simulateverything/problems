---
id: stellarator-coil-winding-optimizer
title: Magnet coil sets for stellarators that can be built
short: A tool that designs the twisted magnet coils of a fusion cage so the field is right and the coils can actually be made.
field: plasma
tags:
- stellarator
- coil design
- optimization
- magnets
- fusion
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: A new stellarator shape could go from paper to a buildable magnet set in days instead of months of hand repair.
target:
- metric: Normal field error on the plasma boundary, relative RMS, vs the target field of published designs
  goal: ≤ 10⁻³
- metric: Coil-to-coil spacing and maximum coil curvature, checked against the engineering limits in the benchmark spec
  goal: Both within limits, pass/fail
- metric: Wall time to a feasible coil set from a fresh start, one 32-core CPU node
  goal: ≤ 2 hours
compute: A full coil optimization needs thousands of field and force evaluations, so one CPU node runs a design in hours. Sweeps over many shapes benefit from a GPU.
starting_points:
- name: SIMSOPT
  url: https://github.com/hiddenSymmetries/simsopt
  note: Open Python toolkit with coil and field optimization routines to build on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A stellarator confines hot plasma with a magnetic cage made of twisted coils. The shape of the plasma is set by the field, and the field is set by the coils. Designers can write down a target field and ask a computer for coils that produce it.

The trouble is that coils have to be real objects. They cannot cross each other, bend too sharply, or sit too close together, and they must survive the large forces they feel when current flows. Most tools fit the field well and treat the engineering limits as an afterthought. The result looks good on screen and then needs weeks of rework before anyone could wind it.

This problem asks for a coil-design tool that treats the engineering limits as part of the optimization. Given a target plasma shape, it should return a coil set that matches the field, stays inside the limits, and runs fast enough to repeat across many candidate shapes.

## Why it matters

Stellarator design teams run a coil optimizer on every candidate shape. On day one, a team would feed in a new plasma shape, get a buildable coil set back, and compare the cost and field quality of two shapes in one afternoon.

## The benchmark

Status: **needed**.

Reference data are published target fields and the coil sets built from them, plus a written list of engineering limits for spacing, curvature and length. Part of the test is held out: the benchmark keepers generate fresh target shapes with a fixed random generator after the code is frozen, and check the final field with a high-accuracy field calculation.

The harness reports field error, limit violations and wall time on one 32-core CPU node.

## What exists today

Open toolkits such as SIMSOPT and STELLOPT can optimize coils against a target field and include some engineering penalties. They reach a good field fit, but the engineering limits are usually soft penalties rather than hard constraints. Many published coil sets need manual repair before they meet the spacing and curvature rules. Honest status: useful for research, but not yet a push-button tool for hard engineering limits.

## Where to start

Start from the coil-optimization routines in SIMSOPT and write the engineering limits as hard constraints, using a penalty method with a continuation schedule or an augmented Lagrangian. Use automatic differentiation for the field gradients so the optimizer gets exact sensitivities. Test first on simple circular-coil cases where the answer is known, then move to published target shapes. Log every run so the benchmark can repeat your setup.

## What counts

A coil set that meets the field-error target and every engineering limit, inside the wall-time target, meets the goal. Partial credit goes to coil sets that satisfy the limits on the fixed set of published shapes, even if the field error is looser.
