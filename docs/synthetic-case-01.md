# Synthetic case 01: local drainage-sensitivity demonstration

## Status

`SYNTHETIC_PLANNING_RUN_COMPLETED` - two planning-engine runs completed in the QGIS 3.44.10 Python runtime on 2026-07-23 KST.

## Purpose

Show an auditable workflow for a QGIS flood-screening plugin without using a client case, a private SWMM project, external terrain, OSM, SoilGrids, Earth Engine, or an observed flood claim.

## Controlled setup

- Terrain: locally generated 400 m x 400 m basin, 80 x 80 cells, 5 m resolution, EPSG:3857.
- Rainfall: uniform 80 mm over 2 h.
- Simulation: 4 h total, 5 min steps, contained edges.
- Soil assumption: 8 mm/h infiltration, 16 mm cumulative infiltration cap, Manning n = 0.045.
- Baseline: no drainage layer.
- Sensitivity run: one synthetic line drain with a 28 mm/h attribute.
- Engine: Flood Simulation Studio 1.1.2 planning raster engine, imported and run through the QGIS 3.44.10 Python runtime.

## Measured synthetic output

| Metric | Baseline | With synthetic drain | Difference |
| --- | ---: | ---: | ---: |
| Flooded area | 14.2525 ha | 14.0950 ha | -1.1% |
| Stored volume | 11,494 m3 | 11,250 m3 | -2.1% |
| Maximum modeled depth | 0.127 m | 0.122 m | -3.9% |
| Drainage removed | 0 m3 | 237 m3 | 1.8% of modeled rainfall volume |

## Reproduce

Recreate the checked visual PDF from the tracked source and the included synthetic-run images:

```powershell
& .\scripts\export_carousel_v5.ps1
```

The underlying planning-engine run requires the listed QGIS and Flood Simulation Studio runtime; this public repository contains the synthetic visual snapshot and its source, not raw local model outputs. Primary local record: `outputs/synthetic-case-01/run_manifest.json`.

## Interpretation boundary

This is evidence that the local workflow can generate inspectable planning-engine outputs under controlled assumptions. It is **not** evidence of a calibrated flood depth, velocity, pipe capacity, real design storm, QGIS UI/plugin-manager validation, engineering certification, client result, assignment, completed work, or payment.
