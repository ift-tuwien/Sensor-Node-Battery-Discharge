# Battery Discharge

This text should document how we determine the battery status of a sensory tool holder (sensor node) based on it’s supply voltage.

The basis of this operation is a [file located at the IFT data server](smb://data.ift.tuwien.ac.at/04_Projekte/02_WPS/00070_SensoryToolHolder/12_Performance-Tests/2026_02_16-Akku-Entladekurve):

```
\\data.ift.tuwien.ac.at\04_Projekte\02_WPS\00070_SensoryToolHolder\12_Performance-Tests\2026_02_16-Akku-Entladekurve
```

**Note:** Unfortunately this data file is rather large and not publicly available.

# Initial Research

- File is really large and [breaks tools such as HDFView](https://github.com/HDFGroup/hdfview/issues/466)
- Displaying in [ICOweb](https://github.com/MyTooliT/ICOweb) works but takes considerable amount of time

# ToDo

- [ ] Resample data
  - Maybe split data and calculate average to get rid of noise
- [ ] Map data from “acceleration” to voltage value
- [ ] Determine function that approximates data
  - Maybe use [`numpy.polyfit()`](https://www.statology.org/creating-manipulating-polynomials-numpy/)
- [ ] Determine function that maps data to battery status (0 – 1) instead of voltage

# Script

## Requirements

In the text below we assume that you installed:

- [just](https://just.systems) and
- [uv](https://docs.astral.sh/uv/).

## Usage

Execute the following command in the root of the repository:

```sh
just
```

# Other Resources

- [ICOtronic package issue](https://github.com/MyTooliT/ICOtronic/issues/29)
- [ICOapi issue](https://github.com/MyTooliT/ICOapi/issues/21)
