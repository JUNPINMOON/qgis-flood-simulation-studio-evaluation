# Synthetic-case experiment contract

## Goal

Demonstrate one auditable sensitivity comparison in Flood Simulation Studio's planning raster engine: a fully local synthetic basin with and without one synthetic line-drain input.

It is a visual screening demonstration. It is not a comparison against SWMM, a real drainage model, observations, or a regulatory standard.

## Governing basis

- Flood Simulation Studio 1.1.2 planning raster engine.
- QGIS 3.44.10 Python runtime.
- Locally generated terrain, rainfall, soil, and drain assumptions described in [synthetic-case-01.md](synthetic-case-01.md).

## Controlled comparison

| Item | Baseline | Sensitivity scenario |
| --- | --- | --- |
| Terrain, rainfall, soil, grid, duration | Fixed synthetic inputs | Same fixed synthetic inputs |
| Drainage treatment | No drain layer | One synthetic 28 mm/h line drain |
| Output record | Maximum-depth raster and summary metrics | Maximum-depth raster and summary metrics |
| Legitimate interpretation | Relative planning-screening pattern | Relative change from that controlled assumption |

## Required record

1. Record the generated terrain, grid, rainfall, infiltration, roughness, duration, and drain parameters.
2. Preserve the baseline and sensitivity output paths plus their returned summary metrics in the run manifest.
3. Label every public visual as a synthetic case and place the non-validation boundary beside the result.
4. Do not import, copy, name, or expose a private project, client artifact, or external source dataset in this case study.

## Completion criteria

- The checked visual PDF can be recreated from the tracked browser source and included visual assets.
- The returned percentage changes agree between the chart, metrics, and text.
- The public repository makes no claim of calibration, velocity, pipe capacity, local design storm, engineering certification, client result, assignment, completed work, or payment.

## Stop path

Stop the synthetic case before any real-site comparison, external data download, QGIS setting change, or private-project access. Those are separate work with their own approval and evidence requirements.
