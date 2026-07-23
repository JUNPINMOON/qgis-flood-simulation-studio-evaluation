"""Run two non-client synthetic catchment scenarios through Flood Simulation Studio.

This is a reproducibility demonstrator, not a calibrated hydrologic or
hydraulic model. It creates all inputs locally and performs no network access.
"""

from __future__ import annotations

import csv
import json
import sys
from dataclasses import asdict
from pathlib import Path

import numpy as np
from osgeo import gdal, osr
from qgis.PyQt.QtCore import QVariant
from qgis.core import (
    Qgis,
    QgsApplication,
    QgsFeature,
    QgsField,
    QgsGeometry,
    QgsPointXY,
    QgsProject,
    QgsVectorLayer,
)


PROJECT = Path(__file__).resolve().parents[1]
PLUGIN_PARENT = Path.home() / "AppData" / "Roaming" / "QGIS" / "QGIS3" / "profiles" / "default" / "python" / "plugins"
OUTPUT_ROOT = PROJECT / "outputs" / "synthetic-case-01"
INPUT_ROOT = PROJECT / "data" / "derived" / "synthetic-case-01"


def write_synthetic_dem(path: Path) -> None:
    """Create a 400 m x 400 m bowl-shaped 5 m DEM in EPSG:3857."""
    size = 80
    cell = 5.0
    coord = (np.arange(size) + 0.5) * cell - (size * cell / 2.0)
    xx, yy = np.meshgrid(coord, coord)
    # A deliberately simple basin with a shallow lower-left outlet saddle.
    dem = 100.0 + 0.000055 * (xx**2 + yy**2) + 0.0007 * xx - 0.00035 * yy
    dem -= 0.45 * np.exp(-((xx + 45.0) ** 2 + (yy - 10.0) ** 2) / (2 * 38.0**2))
    dem += 0.18 * np.exp(-((xx - 10.0) ** 2 + (yy + 25.0) ** 2) / (2 * 18.0**2))

    driver = gdal.GetDriverByName("GTiff")
    dataset = driver.Create(str(path), size, size, 1, gdal.GDT_Float32, ["COMPRESS=LZW"])
    dataset.SetGeoTransform((-200.0, cell, 0.0, 200.0, 0.0, -cell))
    spatial_ref = osr.SpatialReference()
    spatial_ref.ImportFromEPSG(3857)
    dataset.SetProjection(spatial_ref.ExportToWkt())
    band = dataset.GetRasterBand(1)
    band.WriteArray(dem.astype("float32"))
    band.SetNoDataValue(-9999.0)
    band.FlushCache()
    dataset = None


def make_drain_layer() -> QgsVectorLayer:
    layer = QgsVectorLayer("LineString?crs=EPSG:3857", "synthetic_drain", "memory")
    provider = layer.dataProvider()
    provider.addAttributes([QgsField("drain_mmhr", QVariant.Double)])
    layer.updateFields()
    feature = QgsFeature(layer.fields())
    feature.setGeometry(
        QgsGeometry.fromPolylineXY(
            [QgsPointXY(-90.0, 15.0), QgsPointXY(-45.0, 10.0), QgsPointXY(0.0, 5.0)]
        )
    )
    feature.setAttribute("drain_mmhr", 28.0)
    provider.addFeature(feature)
    layer.updateExtents()
    QgsProject.instance().addMapLayer(layer)
    return layer


def request_for(name: str, dem_path: Path, drain_layer_id: str = ""):
    from qgis_flood_simulation_studio.flood_simulation_service import FloodSimulationRequest

    return FloodSimulationRequest(
        solver_backend="planning_raster",
        mode="live_scenario",
        assessment_type="custom",
        aoi_layer_id="",
        dem_source_mode="local_file",
        dem_path=str(dem_path),
        output_dir=str(OUTPUT_ROOT / name),
        output_name=name,
        soil_type="synthetic_loam",
        rainfall_depth_mm=80.0,
        rainfall_duration_hr=2.0,
        simulation_duration_hr=4.0,
        time_step_min=5.0,
        infiltration_mm_hr=8.0,
        max_infiltration_mm=16.0,
        evaporation_mm_hr=0.0,
        drainage_mm_hr=0.0,
        roughness_n=0.045,
        initial_depth_m=0.0,
        max_cells=10000,
        contain_edges=True,
        save_animation_frames=True,
        animation_frame_count=6,
        external_source="Synthetic local input; no external data",
        drainage_layer_id=drain_layer_id,
        drainage_field="drain_mmhr" if drain_layer_id else "",
    )


def load_summary(path: Path) -> dict[str, str]:
    with path.open(newline="", encoding="utf-8") as handle:
        return {row["metric"]: row["value"] for row in csv.DictReader(handle)}


def main() -> None:
    INPUT_ROOT.mkdir(parents=True, exist_ok=True)
    OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)
    dem_path = INPUT_ROOT / "synthetic_basin_dem_5m.tif"
    write_synthetic_dem(dem_path)

    if str(PLUGIN_PARENT) not in sys.path:
        sys.path.insert(0, str(PLUGIN_PARENT))
    from qgis_flood_simulation_studio.flood_simulation_service import FloodSimulationService

    service = FloodSimulationService()
    baseline_request = request_for("baseline", dem_path)
    baseline = service.run(baseline_request)

    drain_layer = make_drain_layer()
    drain_request = request_for("with_synthetic_drain", dem_path, drain_layer.id())
    with_drain = service.run(drain_request)

    manifest = {
        "case_id": "synthetic-case-01",
        "purpose": "Demonstrate a reproducible planning-engine sensitivity comparison, not calibrated flood prediction.",
        "qgis_version": Qgis.QGIS_VERSION,
        "plugin_version": "1.1.2",
        "network_access": False,
        "client_or_private_data": False,
        "inputs": {
            "dem": str(dem_path),
            "grid": "80 x 80 cells at 5 m",
            "terrain": "locally generated synthetic basin",
            "rainfall": "80 mm uniformly over 2 h",
            "simulation": "4 h, 5 min steps, contained edges",
            "soil": "8 mm/h infiltration, 16 mm cumulative cap, Manning n 0.045",
            "drain_sensitivity": "one synthetic line drain with 28 mm/h attribute",
        },
        "requests": {
            "baseline": asdict(baseline_request),
            "with_synthetic_drain": asdict(drain_request),
        },
        "outputs": {
            "baseline": baseline["paths"],
            "with_synthetic_drain": with_drain["paths"],
        },
        "summaries": {
            "baseline": load_summary(Path(baseline["paths"]["summary_csv"])),
            "with_synthetic_drain": load_summary(Path(with_drain["paths"]["summary_csv"])),
        },
    }
    (OUTPUT_ROOT / "run_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "manifest": str(OUTPUT_ROOT / "run_manifest.json")}, indent=2))


if __name__ == "__main__":
    QgsApplication.setPrefixPath(r"C:\Program Files\QGIS 3.44.10\apps\qgis", True)
    app = QgsApplication([], False)
    app.initQgis()
    try:
        main()
    finally:
        app.exitQgis()
