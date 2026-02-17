# Battery Discharge

This text should document how we determine the battery status of a sensory tool holder (sensor node) based on it’s supply voltage.

The basis of this operation is a [file located at the IFT data server](smb://data.ift.tuwien.ac.at/04_Projekte/02_WPS/00070_SensoryToolHolder/12_Performance-Tests/2026_02_16-Akku-Entladekurve):

```
\\data.ift.tuwien.ac.at\04_Projekte\02_WPS\00070_SensoryToolHolder\12_Performance-Tests\2026_02_16-Akku-Entladekurve
```

**Note:** Unfortunately this data file is rather large and not publicly available.

# ToDo

- [ ] Resample data
  - Maybe split data and calculate average to get rid of noise
- [ ] Map data from “acceleration” to voltage value
- [ ] Determine function that approximates data
  - Maybe use [`numpy.polyfit()`](https://www.statology.org/creating-manipulating-polynomials-numpy/)
- [ ] Determine function that maps data to battery status (0 – 1) instead of voltage

# Other Resources

- [ICOtronic package issue](https://github.com/MyTooliT/ICOtronic/issues/29)
- [ICOapi issue](https://github.com/MyTooliT/ICOapi/issues/21)
