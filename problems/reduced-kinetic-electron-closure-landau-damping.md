---
id: reduced-kinetic-electron-closure-landau-damping
title: Reduced kinetic electron closure that keeps Landau damping right
short: A fast fluid-style model for the electrons in a plasma that still gets the damping of waves right, which fluid models usually miss.
field: plasma
tags:
- closure
- landau damping
- reduced kinetic
- fluid
- electrons
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Large plasma simulations could include kinetic wave damping at fluid cost, so the damping is not lost in the model.
target:
- metric: Landau damping rate for a range of wave numbers vs the full kinetic dispersion relation, relative error
  goal: ≤ 5 %
- metric: Nonlinear wave saturation level vs a full Vlasov reference on held-out benchmark cases, relative difference
  goal: ≤ 10 %
- metric: Cost per time step of the reduced model vs the full kinetic run, one H100 GPU
  goal: ≤ 1/100
compute: A few hundred GPU-hours for the reference Vlasov runs and the closure tests. The final model adds a small cost to a fluid code.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Fluid models treat a plasma by its averages, such as density, velocity and temperature. They are cheap and easy to run in large simulations. Their weak point is that they cannot capture wave damping that comes from the particles moving near the wave speed. That damping is real, and it sets how waves and turbulence die away.

A closure is the rule that expresses the missing kinetic effect in terms of the fluid quantities. Good closures for the electrons are hard to build, because the damping depends on the shape of the distribution at speeds close to the wave speed, and the averages do not carry that information.

The problem asks for a reduced electron closure that reproduces the kinetic damping rates across a range of wave numbers, and the saturated wave level, checked against full kinetic calculations on held-out cases.

## Why it matters

Large plasma simulations, such as those of turbulence and of heating, use fluid electrons for speed. On day one, a team could add the kinetic damping to its fluid run and see whether its waves decay at the right rate.

## The benchmark

Status: **needed**.

The reference is the full kinetic dispersion relation for a range of wave numbers, and full Vlasov runs for saturation on benchmark cases. Held-out wave numbers and initial distributions are generated after the closure is frozen. The harness compares damping rates and saturation levels on that set, and times the cost per step against the full run on one H100.

## What exists today

Fluid closures for Landau damping exist, such as the classical multi-moment closures. They are accurate for a limited range of wave numbers and fail for strong damping and for non-Maxwellian distributions. Full kinetic calculations are accurate but expensive, and the gap between them is a known problem in plasma modelling.

## Where to start

Start with the linear damping rate and the classical closure, and find the wave numbers where it fails. Build a closure with more moments, and test it against the full dispersion relation. Check the nonlinear saturation after the linear rates match. Report the range of wave numbers where the closure holds, and its cost relative to the full run.

## What counts

A closure that meets the damping, saturation and cost targets on the held-out cases meets the problem. Partial credit goes to a closure that matches the linear damping rate only, or one that is accurate at a single wave number.
