---
id: ice-crystal-optics-library
title: Light-scattering properties of ice crystals in clouds
short: A compact description of how ice crystals of many shapes scatter sunlight and infrared, so that climate models stop assuming one shape for all of them.
field: climate
tags:
- ice clouds
- single scattering
- optical properties
- cirrus
- radiation
difficulty: 66
benchmark: needed
status: open
reviewed: false
unlocks: Models could tell how ice clouds of different shapes warm or cool the planet, which is one of the largest open questions in cloud radiation.
target:
- metric: Extinction and asymmetry parameter for ice crystals of several shapes, against a high-accuracy scattering reference on hidden shapes (relative error)
  goal: ≤ 5 %
- metric: Shortwave and longwave cloud radiative effect of a test cirrus case, against the reference (absolute error)
  goal: ≤ 3 W/m²
- metric: Cost to evaluate the optics for one cloud layer, one 64-core CPU node
  goal: ≤ 10 μs
compute: Several GPU-weeks or CPU-weeks to build the reference scattering database. Each fit runs on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Ice crystals in cirrus clouds come in many shapes: plates, columns, rosettes and irregular grains. Their shape decides how they scatter sunlight and infrared light. Cirrus clouds can warm the planet by trapping heat or cool it by reflecting sunlight, depending on their properties.

Climate models usually assume a single shape for all ice crystals, or use a simple fit. The fit can be wrong for particular clouds, and the choice can noticeably change the cloud radiative effect. Full scattering calculations for each shape are accurate but far too costly for a model.

This problem asks for a compact library or parameterization of ice crystal optics that covers a range of shapes and sizes. It should match a high-accuracy scattering reference on hidden shapes and give the right cloud radiative effect in test cases.

## Why it matters

Cloud physicists and climate modellers would use it on day one to test how cirrus clouds change the energy budget. The result would show whether the ice shape assumption matters for the warming in their models.

## The benchmark

Status: **needed**.

The reference is high-accuracy light-scattering calculations for a set of ice crystal shapes and sizes, computed with an established method. The benchmark keepers hold back a hidden set of shapes, generated after the library is frozen. The harness reports the optical property errors on the hidden shapes, the cloud radiative effect error in a test cirrus case and the cost of one evaluation on one 64-core CPU node.

## What exists today

Climate models use a few fixed ice optics schemes, usually tied to a single crystal shape and a size fit. Scattering calculations exist for many shapes, but they are costly and not built into models. The effect of shape is known to matter, but the best way to represent it in a model is not settled.

## Where to start

Compute the extinction and asymmetry parameter for a set of shapes using a standard scattering method. Find which shape and size parameters explain the spread. Fit a small set of basis functions or a lookup table in terms of effective size and a shape parameter. Test the fit on shapes held back from fitting, and compute the radiative effect of a test cirrus case with the result.

## What counts

Meets the target if all three lines pass on hidden shapes. Partial credit for a library that passes the optics line for the common shapes, or one that matches the radiative effect for one cirrus type but not for others.
