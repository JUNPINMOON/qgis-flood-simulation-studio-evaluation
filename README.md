# QGIS Flood Screening: Synthetic Sensitivity Test

An evidence-led visual case study of a single controlled drainage assumption in the Flood Simulation Studio planning raster engine.

![Five-page synthetic sensitivity-test carousel cover](web/public/assets/hero-comparison.png)

## What this repository proves

- A local, synthetic 400 m × 400 m basin can produce inspectable planning-engine outputs in the QGIS 3.44.10 Python runtime.
- One synthetic 28 mm/h line-drain input can be compared against an otherwise fixed baseline.
- The inputs, output rasters, summary metrics, and run path can be retained as a traceable record.

## What it does **not** prove

This repository does not contain client data, a real-site model, a calibrated flood depth or velocity, pipe capacity, a local design storm, engineering certification, a client outcome, completed work, or payment.

## Visual case study

- [Open the final PDF carousel](outputs/pdf/qgis-flood-screening-synthetic-case-01-v5.pdf)
- [Design contract](DESIGN.md)
- [Carousel source](web/carousel.html)
- [Design reboot and component-system decision](docs/design-reboot.md)
- [Crawl4AI reference-pattern study](docs/reference-patterns.md)
- [Synthetic-case parameters and output boundary](docs/synthetic-case-01.md)
- [Experiment contract](docs/experiment-contract.md)

The five pages use a browser-first print layout: a single editorial hierarchy, one real local-run visual on every page, embedded system fonts, and explicit limits next to the result.

## Rebuild the PDF

```powershell
& .\scripts\export_carousel_v5.ps1
```

The script prints `web/carousel.html` through local Chrome into `outputs/pdf/`. It requires no hosted service and does not change QGIS settings.

## Controlled synthetic result

| Metric | Baseline | With synthetic drain | Difference |
| --- | ---: | ---: | ---: |
| Flooded area | 14.2525 ha | 14.0950 ha | -1.1% |
| Stored volume | 11,494 m3 | 11,250 m3 | -2.1% |
| Maximum modeled depth | 0.127 m | 0.122 m | -3.9% |

These values are a sensitivity demonstration under fixed synthetic assumptions, not a real-world prediction.
