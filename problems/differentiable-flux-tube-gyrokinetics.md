---
id: differentiable-flux-tube-gyrokinetics
title: Differentiable flux-tube gyrokinetic solver for gradient-based design
short: A version of the turbulence solver that reports how its heat-flux answer changes when a magnetic shape or profile is adjusted, so designs can be optimized directly.
field: plasma
tags:
- gyrokinetics
- automatic differentiation
- optimization
- design
- flux-tube
difficulty: 38
benchmark: needed
status: open
reviewed: false
unlocks: Plasma shapes could be optimized for low turbulent heat loss by gradient descent instead of hand-tuned scans.
target:
- metric: Gradients of linear growth rate and heat flux with respect to shape parameters vs finite differences of the reference solver, relative error
  goal: ≤ 1 %
- metric: Heat flux vs GENE on the Cyclone base case, relative difference
  goal: ≤ 5 %
- metric: Wall time for one gradient evaluation of a nonlinear case, one H100 GPU
  goal: ≤ 3× the forward run
compute: One H100 GPU for development. Validation needs finite-difference reference runs on a CPU cluster.
starting_points:
- name: GENE
  url: https://genecode.org
  note: The reference solver whose forward results and finite differences define the target.
- name: GX
  url: https://bitbucket.org/gyrokinetics/gx
  note: A GPU-native gyrokinetic code that shows how the core solver is organized.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A gyrokinetic solver takes the magnetic shape and the temperature and density profiles, and returns the turbulent heat flux. Designers want the reverse: change the shape to lower the heat flux. That needs the gradient, meaning how much the flux moves when each input moves a little.

Today that gradient is estimated by running the solver several times with small changes, which is slow and noisy for many inputs at once. Automatic differentiation can compute the gradient in one pass, but only if every step of the solver is written so the derivatives can be carried through it.

The problem asks for a solver whose gradients match finite-difference estimates from the reference code, and whose forward results still match that code.

## Why it matters

Stellarator and tokamak designers optimize shapes against many objectives. On day one, a team could run a gradient-based search over shape parameters and see the heat flux respond directly, not through a coarse grid of runs.

## The benchmark

Status: **needed**.

The reference is the Cyclone base case and a set of shaped geometries, with forward heat fluxes from GENE and finite-difference gradients computed by running GENE at small offsets. The harness checks forward agreement and gradient agreement on a held-out set of shapes generated after the solver is frozen. The timing test runs one gradient evaluation of a nonlinear case on one H100.

## What exists today

Automatic differentiation is used in some plasma and fluid codes, and gradient-based optimization of plasma shapes is established for equilibrium and ideal stability. For gyrokinetic turbulence, the gradients are usually estimated by finite differences or by reduced models, because the nonlinear solver is not built to carry derivatives. The gap is a gradient that is correct for the full nonlinear flux.

## Where to start

Start with the linear solver. Check that the derivatives of the growth rate match finite differences, then move to the nonlinear solver. Write the time-stepping loop so the derivative information can pass through it, or use a checkpointing scheme if memory is tight. Compare gradients against finite differences at several step sizes, since very small steps lose accuracy. Document where the gradients are reliable and where they are not.

## What counts

A solver that meets the gradient, forward and timing targets on the held-out shapes meets the problem. Partial credit goes to a correct linear gradient, or to a nonlinear forward solver that is differentiable but whose gradients are not yet checked against finite differences.
