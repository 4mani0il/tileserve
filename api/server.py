from fastapi import FastAPI, Query
from fastapi.responses import StreamingResponse
from typing import Optional
import zipfile, os
from io import BytesIO
import math

app = FastAPI()

TILE_DIR = "./tiles"

def deg2num(lat_deg, lon_deg, zoom):
    lat_rad = math.radians(lat_deg)
    n = 2.0 ** zoom
    xtile = int((lon_deg + 180.0) / 360.0 * n)
    ytile = int((1.0 - math.log(math.tan(lat_rad) + 1 / math.cos(lat_rad)) / math.pi) / 2.0 * n)
    return xtile, ytile

@app.get("/download_range")
def download_range(
    lat_min: float = Query(..., ge=-85, le=85),
    lat_max: float = Query(..., ge=-85, le=85),
    lon_min: float = Query(..., ge=-180, le=180),
    lon_max: float = Query(..., ge=-180, le=180),
    z_min: int = Query(10, ge=0, le=18),
    z_max: int = Query(14, ge=0, le=18)
):
    if lat_min > lat_max or lon_min > lon_max or z_min > z_max:
        return {"error": "Invalid bounds or zoom range"}

    mem_zip = BytesIO()
    with zipfile.ZipFile(mem_zip, mode="w", compression=zipfile.ZIP_DEFLATED) as zf:
        for z in range(z_min, z_max + 1):
            x_start, y_start = deg2num(lat_max, lon_min, z)
            x_end, y_end = deg2num(lat_min, lon_max, z)

            for x in range(x_start, x_end + 1):
                for y in range(y_start, y_end + 1):
                    tile_path = f"{TILE_DIR}/{z}/{x}/{y}.pbf"
                    if os.path.exists(tile_path):
                        arcname = f"{z}/{x}/{y}.pbf"
                        zf.write(tile_path, arcname=arcname)
    mem_zip.seek(0)
    return StreamingResponse(
        mem_zip,
        media_type="application/zip",
        headers={"Content-Disposition": "attachment; filename=tiles.zip"}
    )
