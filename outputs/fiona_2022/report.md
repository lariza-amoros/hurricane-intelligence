# Hurricane Fiona (2022) — Scientific Report

## 1. Executive Summary

Fiona reached Category 4, with maximum sustained winds of 120 knots (138.09 mph) and a minimum recorded central pressure of 931 hPa. Its recorded track spans 324 hours (13.5 days). The dataset contains six landfall records and 16 observations at major-hurricane intensity. This report analyzes historical NOAA National Hurricane Center best-track data. It does not provide an operational forecast.

## 2. Hurricane Characteristics

| Metric | Result |
|---|---:|
| Maximum sustained winds | 120 knots (138.09 mph) |
| Peak category | 4 |
| Minimum recorded central pressure | 931 hPa |
| Time of maximum recorded wind | September 21, 2022, 06:00 UTC |
| Position at the maximum-wind observation | 23.5° N, 71.8° W |
| Mean recorded sustained wind speed | 69.18 knots |
| Recorded track duration | 324 hours (13.5 days) |
| Landfall records | 6 |
| Major-hurricane observations | 16 |
| Wind–pressure correlation | −0.8675 |

## 3. Scientific Interpretation

The recorded wind speed and central pressure were negatively correlated. Higher wind speeds tended to occur with lower central pressure along Fiona’s recorded track. The 16 major-hurricane observations count records at that intensity. Estimating how long Fiona remained a major hurricane would require examining the intervals between records.

## 4. Validation Findings

The reported numerical values match the results in [metrics.json](metrics.json). The 324-hour duration is the interval between the first and last recorded observations. The listed coordinates are from the maximum-wind observation. The minimum pressure is a separate statistic across the track.

The generated report inferred coastal impacts and the frequency of intense periods from the available counts and described 931 hPa as typical of major hurricanes. This version retains the observed counts and pressure and removes those interpretations. The [original generated report](report_generated.md) is the version scored in the module 12 comparison.

## 5. Data Limitations

The recorded observations describe location, intensity, and flagged landfall records. The supplied data do not quantify rainfall, storm surge, fatalities, or economic damage. Additional observations would be needed to assess those effects or resolve short-term intensity changes between records.

## 6. References

- [NOAA National Hurricane Center, Atlantic HURDAT2 best-track data](https://www.nhc.noaa.gov/data/)
