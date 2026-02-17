# -- Imports ------------------------------------------------------------------

from datetime import timedelta
from pathlib import Path
from scipy.signal import decimate

from pandas import read_hdf

# -- Path ---------------------------------------------------------------------

filename = "Battery Discharge.hdf5"
filepath = Path("Documents") / filename
data = read_hdf(filepath, key="acceleration")
timestamps = data["timestamp"] / 1_000_000
values = data["x"]
duration = timedelta(seconds=timestamps.iloc[-1] - timestamps.iloc[0])
print(f"Duration: {duration}")
first = values.iloc[0]
last = values.iloc[-1]
print(f"100%: {first}")
print(f"0%: {last}")
