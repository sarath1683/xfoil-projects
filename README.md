# S1223: Wind Tunnel vs Track Reynolds Number

**Does a trip strip close the Reynolds-number gap between a wind tunnel model and the real car?**

This is part of a weekly series of small F1 and aerodynamics studies done with [XFOIL](https://web.mit.edu/drela/Public/web/xfoil/).

![Cf comparison](s1223/cf_compare.png)

## Background

The FIA limits F1 wind tunnel models to 60% scale and 50 m/s wind speed. That gives a model only about 37% of the real car's Reynolds number. An illustrative 25 cm wing element sees about **Re 1.3 million on track**, but only about **Re 0.5 million in the tunnel**. That range is where laminar-to-turbulent transition and separation bubbles are sensitive to Re.

Wind tunnel engineers fit **trip strips** to force transition at a fixed point. This study checks whether a trip makes the model behave like the full-scale flow.

## Setup

| Item | Value |
|---|---|
| Airfoil | Selig S1223 (high lift, 12.1% thick, 8.7% camber) |
| Panels | 200 (`PPAR`) |
| Transition model | eN, Ncrit = 9 |
| Angle sweep | α = -2° to 18°, step 0.5° |
| Mach | 0 (incompressible) |

| Case | Re | Transition |
|---|---|---|
| Model, free | 0.5 M | free |
| Track, free | 1.3 M | free |
| Model, tripped | 0.5 M | forced at x/c = 0.05 |
| Track, tripped | 1.3 M | forced at x/c = 0.05 |

## Files

| File | What it is |
|---|---|
| `s1223.dat` | Airfoil coordinates (Selig format, from the UIUC Airfoil Coordinates Database) |
| `re_study.py` | Runs the four polar sweeps and plots the lift curve, drag polar and transition location |
| `plot_cf.py` | Plots upper-surface skin friction at α = 8° from the XFOIL `DUMP` files |
| `polar_*.txt` | XFOIL polar output for each case |
| `bl_*.txt` | Boundary-layer dumps at α = 8° (`m_free`, `t_free`, `m_trip`) |
| `s1223_reynolds.png` | Polar comparison plot |
| `cf_compare.png` | Skin-friction comparison plot |

## How to run

Requirements: XFOIL, Python 3, numpy and matplotlib.

```bash
sudo apt install xfoil python3-numpy python3-matplotlib
python3 re_study.py      # writes polar_*.txt and s1223_reynolds.png
```

To make the boundary-layer files, run these commands in XFOIL:

```
LOAD s1223.dat
PPAR
N
200


OPER
VISC 500000
ITER 300
ALFA 8
DUMP bl_m_free.txt
RE 1300000
ALFA 8
DUMP bl_t_free.txt
RE 500000
VPAR
XTR 0.05 0.05

ALFA 8
DUMP bl_m_trip.txt
QUIT
```

Then run `python3 plot_cf.py`.

**Notes on the Ubuntu `xfoil` package:**
- `PPAR` takes `N`, then the number of nodes on its own line.
- Scripted runs crash at `PPAR` when graphics are turned off with `PLOP` / `G`, so the script leaves graphics on.
- `VISC` is a toggle. Use `RE` to change Reynolds number while staying in viscous mode.

## Results at α = 8°

| Case | CL | CD | CDf | CDp | Top transition x/c |
|---|---|---|---|---|---|
| Model 0.5M, free | 2.013 | 0.0215 | 0.0066 | 0.0148 | 0.331 |
| Track 1.3M, free | 2.063 | 0.0163 | 0.0055 | 0.0108 | 0.297 |
| Model 0.5M, tripped | 1.879 | 0.0294 | 0.0100 | 0.0194 | 0.05 (forced) |

![Polar comparison](s1223/s1223_reynolds.png)

## Findings

1. **Laminar separation bubble.** With free transition, the upper surface has a bubble (Cf < 0). It covers about x/c 0.26 to 0.34 (about 8% of the chord) at Re 0.5M, and only about 0.27 to 0.30 (about 3%) at Re 1.3M.
2. **Drag penalty at model scale.** The larger bubble gives about **30% more drag** at model Re (CD 0.0215 vs 0.0163) for similar lift. Transition sits about 0.04c further back at every angle.
3. **The trip removes the bubble but doesn't close the gap.** Forcing transition at 5% makes almost the whole surface turbulent. Skin friction rises by about 50%, the boundary layer is thicker at the trailing edge, and lift drops (CL 1.88 vs 2.06 on track). Near stall, the CL gap between model and track grows from about 0.07 (free) to about **0.2 (tripped)**.
4. **What the trip is for.** It makes transition *predictable* and repeatable, so comparisons between designs can be trusted, but it does not turn a 0.5M flow into a 1.3M flow.

## Limitations

- A 2D, single-element airfoil, upright, with **no ground effect**. Real F1 wings are inverted, multi-element and shaped by endplates and vortices.
- XFOIL is a panel method with a boundary-layer model. It is **unreliable at and beyond stall**, so CLmax values are approximate, and angles that did not converge are missing from the polars.
- Ncrit = 9 assumes a very quiet freestream. Real on-track flow is more turbulent (Ncrit closer to 3 to 5).
- The XFOIL trip is an ideal instant transition. A real trip strip also adds a small amount of its own drag.

**These results illustrate the physics. They are not F1 data.**

## Possible next steps

- Add Mach effects (M 0.15 model vs M 0.24 track)
- Check Ncrit sensitivity for the track case (`N 4`)
- Compare Cp distributions at α = 8° to show the bubble plateau
