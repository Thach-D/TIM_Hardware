from pathlib import Path

import numpy as np
import pandas as pd

LEVEL_METER_CSV = Path(__file__).with_name("Level Meter - Combined.csv")


def _interpolate_curve(data, level_cm, column):
    height_mm, volume_L = data.iloc[:, column:column + 2].dropna().to_numpy().T
    return np.interp(level_cm, height_mm / 10, volume_L)


def level_meter_0deg_to_volume(level_cm):
    """Interpolate 0-degree readings in cm to helium volumes in liters."""
    data = pd.read_csv(LEVEL_METER_CSV)
    return _interpolate_curve(data, level_cm, 8)


def level_meter_to_vol(level_cm, tilt_deg, csv_file="Level Meter - Combined.csv"):
    """Interpolate a reading in cm and tilt in degrees to a volume in liters."""
    csv_path = Path(csv_file)
    if csv_path == Path(LEVEL_METER_CSV.name) and not csv_path.exists():
        csv_path = LEVEL_METER_CSV
    data = pd.read_csv(csv_path)
    volumes = [_interpolate_curve(data, level_cm, column) for column in (8, 6, 4, 2, 0)]
    return float(np.interp(tilt_deg, [0, 15, 30, 45, 60], volumes))
