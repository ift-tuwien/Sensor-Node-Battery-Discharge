# -- Imports ------------------------------------------------------------------

from datetime import timedelta
from math import ceil
from pathlib import Path

from matplotlib.pyplot import show, subplots
from numpy import linspace
from pandas import DataFrame, read_hdf
from scipy.signal import resample

# -- Path ---------------------------------------------------------------------

filename = "Battery Discharge.hdf5"
filepath = Path("Documents") / filename
data = read_hdf(filepath, key="acceleration")
data["timestamp"] = data["timestamp"] / 1_000_000
print(f"Data:\n{data}")

timestamps = data["timestamp"]
values = data["x"]
duration = timedelta(seconds=timestamps.iloc[-1] - timestamps.iloc[0])
print(f"\nDuration: {duration}")

number_resampled_values = ceil(duration.total_seconds())
values_resampled = resample(values, num=number_resampled_values)
timestamps_resampled = linspace(
    start=0.0, stop=duration.total_seconds(), num=number_resampled_values
)

resampled_data = DataFrame(
    zip(timestamps_resampled, values_resampled),
    columns=["Time", "Value"],
)
resampled_data.to_csv(filepath.with_suffix(".csv"), index=False)

_, axes = subplots()
axes.plot(
    linspace(
        start=0.0, stop=duration.total_seconds(), num=number_resampled_values
    ),
    values_resampled,
)

axes.set(
    xlabel="Time [s]",
    ylabel="Voltage",
    title="Battery Discharge STH",
)
axes.grid()
show()
