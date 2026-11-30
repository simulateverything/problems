---
id: fe-die-package-conduction-solver
title: Open finite-element solver for die and package heat flow
short: A fast, open solver for how heat spreads through a whole chip and its package, from the silicon up to the heat sink.
field: electronics
tags:
- finite element
- package thermal
- heat conduction
- die
- open solver
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: A small design team could check package cooling options on a laptop in minutes rather than booking a commercial licence.
target:
- metric: Steady temperature rise in held-out multi-material 3D packages, relative error vs fine-mesh reference
  goal: ≤ 3 %
- metric: 'Analytic benchmarks: 1D and 3D spreading problems with known solutions, maximum error'
  goal: ≤ 0.5 %
- metric: Wall time for a 10 million cell package model, one 16-core CPU workstation
  goal: ≤ 5 min
compute: One CPU workstation for each model. Meshing and solving a 10 million cell model takes minutes with a good sparse solver.
starting_points:
- name: FEniCS
  url: https://fenicsproject.org
  note: A mature open finite-element framework that can express the conduction equations directly.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A chip is a stack of thin layers: silicon, metal wiring, solder, a lid and a heat sink. Heat leaves through this stack, and the temperature the chip reaches depends on how well each layer conducts heat and how the heat spreads sideways.

The physics is standard heat conduction, solved as a partial differential equation on a mesh. The difficulty lies in the geometry: thin layers, large contrasts in material properties and many small features. A mesh that resolves those features is large, and the solver has to be quick enough to try many package designs.

The task is to build an open, checked solver for steady and transient heat flow in full packages. It should give reliable temperatures against fine-mesh references and run quickly on ordinary hardware.

## Why it matters

Package and thermal engineers use these solvers to choose lids, heat spreaders and solder materials. On day one, a team could run many package variants overnight and compare the hottest point in each, without a per-seat commercial licence.

## The benchmark

Status: **needed**.

Analytic problems with exact solutions, such as spreading from a small heat source in a layered slab, test the discretisation. For full packages, the reference is a finer-mesh solution from a well-tested open finite-element code, run on the same geometry. A held-out set of package geometries, defined after the solver is frozen, tests generalisation. Speed is timed on one 16-core CPU node for a fixed 10 million cell model. Report the mesh and solver settings with each result.

## What exists today

General finite-element codes such as FEniCS can solve heat conduction in 3D, and they are open. Commercial thermal tools are widely used in industry and are closed. Open codes can be accurate but need expert setup for each package, and automated meshing of thin layers is still labour-intensive. The physics is solved; a fast, package-ready workflow is less common in the open world.

## Where to start

Start with the analytic spreading problems and make the solver pass them. Then build a package-geometry mesher that keeps thin layers well resolved without refining everything. Use an algebraic multigrid preconditioner for the linear solves. Compare against a fine-mesh run on five simple packages before tackling real layouts. Document every meshing rule, since users must be able to repeat the results. Add transient heating once the steady results are checked.

## What counts

A solution meets the target if it passes the accuracy lines on held-out packages and the timing on the reference node. Partial credit is given for passing the analytic benchmarks, and for a working mesher that matches the fine-mesh reference within the error limit.
