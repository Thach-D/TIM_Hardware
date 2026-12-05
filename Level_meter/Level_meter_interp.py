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


def level_meter_0deg_to_volume_from_arrays(level_cm):
    """Interpolate 0-degree readings in cm using the built-in calibration in liters."""
    heights_cm = np.array([
        0, 1, 2, 3, 4, 5, 6, 7, 8, 9,
        10, 11, 12, 13, 14, 15, 16, 17, 18, 19,
        20, 21, 22, 23, 24, 25, 26, 27, 28, 29,
        30, 31, 32, 33, 34, 35, 36, 37, 38, 39,
        40, 41, 42, 43, 44, 45, 46, 47, 48, 49,
        50, 51, 52, 53, 54, 55, 56, 57, 58, 59,
        60, 61, 62,
    ])
    volumes_L = np.array([
        1.84006309, 4.07977032, 7.09755989, 10.85150909, 15.26692037,
        20.34085409, 25.48995236, 30.63905063, 35.7881489, 40.93724716,
        46.08634543, 51.2354437, 56.38455511, 61.5336467, 66.68273851,
        71.83183677, 76.98093504, 82.13003331, 87.27913158, 92.42822985,
        97.57732812, 102.72642638, 107.87552465, 113.02462292, 118.17372119,
        123.32281946, 128.47191773, 133.62101599, 138.7701143, 143.91921253,
        149.0683108, 154.21740907, 159.36650734, 164.5156056, 169.66470387,
        174.81380214, 179.96290041, 185.11199868, 190.26109695, 195.41019521,
        200.55929348, 205.70839175, 210.85749002, 216.00658829, 221.15568656,
        226.30334712, 231.41135584, 236.51936457, 241.62621213, 246.70300349,
        251.6883656, 256.50130731, 260.99633518, 265.03670458, 268.60844471,
        271.70524555, 274.32079102, 276.44875602, 278.08891538, 279.30948443,
        280.11206692, 280.40824377, 280.40955881,
    ])
    return np.interp(level_cm, heights_cm, volumes_L)


def level_meter_to_vol(level_cm, tilt_deg, csv_file="Level Meter - Combined.csv"):
    """Interpolate a reading in cm and tilt in degrees to a volume in liters."""
    csv_path = Path(csv_file)
    if csv_path == Path(LEVEL_METER_CSV.name) and not csv_path.exists():
        csv_path = LEVEL_METER_CSV
    data = pd.read_csv(csv_path)
    volumes = [_interpolate_curve(data, level_cm, column) for column in (8, 6, 4, 2, 0)]
    return float(np.interp(tilt_deg, [0, 15, 30, 45, 60], volumes))
