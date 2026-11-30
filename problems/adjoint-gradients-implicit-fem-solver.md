---
id: adjoint-gradients-implicit-fem-solver
title: Exact gradients for an implicit finite-element solver
short: A way to get the exact sensitivity of a structural or thermal simulation to all of its design inputs, at a cost close to one extra run.
field: methods
tags:
- adjoint
- differentiable
- finite-element
- sensitivity
- optimization
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Design optimisation could use gradient-based methods on full simulations, so a design can be tuned in tens of steps rather than thousands of trial runs.
target:
- metric: Maximum relative error of each gradient entry against central finite differences, over 50 held-out parameter settings with 100 inputs each
  goal: ≤ 10⁻⁵
- metric: Cost of one gradient with respect to 10⁴ inputs, as a ratio to one forward solve, on one 16-core CPU node
  goal: ≤ 3
- metric: Wall time for one gradient of a linear elastic model with 10⁶ degrees of freedom, one 16-core CPU node
  goal: ≤ 20 s
- metric: Licence of the code
  goal: OSI-approved, builds from source
compute: A laptop or one CPU node is enough. The benchmark needs a few hundred test cases of moderate size.
starting_points:
- name: JAX
  url: https://github.com/jax-ml/jax
  note: An automatic differentiation library, a common base for differentiable solvers.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Engineers often want to know how a result changes when they change a design input, such as the thickness of a beam or the conductivity of a material. The answer is a gradient, the rate of change with respect to every input at once. With a simulation that has thousands of inputs, computing gradients by changing each input in turn costs thousands of runs.

Adjoint methods give the full gradient for about the cost of one extra solve, by solving a related system backwards through the simulation. For implicit solvers, which solve a system of equations at each step, the adjoint needs the derivatives of that system, and bugs there are easy to make and hard to find. Finite-difference checks are useful but slow and noisy.

The problem asks for an adjoint implementation for an implicit finite element solver that matches finite-difference gradients on held-out cases and costs only a small multiple of a forward solve.

## Why it matters

Engineers doing topology and shape optimisation depend on gradients to converge in a sensible number of design iterations. On day one, a designer would plug the adjoint into an optimiser, run it on a bracket or heat sink, and see whether the design converges in tens of steps rather than thousands.

## The benchmark

Status: **needed**.

The reference is central finite differences computed with the forward solver, using step sizes checked for convergence. The benchmark uses linear elastic and steady heat models on meshes of several sizes, with 100 inputs each. Fifty parameter settings are held out by the benchmark keepers and released after the code is frozen. The harness compares each gradient entry against finite differences, and records the time for one gradient against one forward solve on a 16-core CPU node.

## What exists today

Automatic differentiation tools, such as JAX and the adjoint frameworks built into several finite element packages, can produce gradients for many simulations. Their results are generally reliable on small problems. Memory cost, and the handling of nonlinear solves and time stepping, remain common limits. Few open tools publish gradient checks across a wide range of implicit solvers.

## Where to start

Start with a single linear elastic solve and derive the adjoint by hand, then check it against finite differences. Add a scalar output such as compliance, then many inputs. Next add a nonlinear material and check that the implicit function theorem is applied correctly. Keep the forward solve and its linear solver fixed while testing, so errors can be traced. Make the gradient checks the first tests in the suite.

## What counts

Meeting the gradient accuracy and cost lines earns full credit. Partial credit goes to a correct adjoint for linear problems that misses the nonlinear case, or one that meets the accuracy line but costs more than the cost line allows.
