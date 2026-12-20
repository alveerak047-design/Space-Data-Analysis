# Space Data Analysis Using Python

## Project Overview

This project explores exoplanet data using Python and scientific data analysis techniques.

Exoplanets are planets that orbit stars outside our Solar System. The project uses data obtained from the NASA Exoplanet Archive to investigate exoplanet discoveries, detection methods, and planetary radius measurements.

The main objective is to explore patterns in the available data and communicate the findings through statistical analysis and scientific visualisations.

## Research Objectives

1. Examine the number of exoplanets recorded in the dataset.
2. Analyse the distribution of exoplanet discovery methods.
3. Explore the number of discoveries recorded across different years.
4. Study the distribution of exoplanet radii.
5. Compare planetary radius measurements across discovery methods.

## Dataset

- **Source:** NASA Exoplanet Archive
- **Dataset:** Planetary Systems Composite Parameters (PSCompPars)
- **Records:** 6,488
- **Columns:** 84
- **Dataset file:** PSCompPars_2026.12.20_00.31.26.csv

[Visit NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/)

The analysis uses a downloaded dataset snapshot. Results represent the contents of that snapshot and may change as the archive is updated.

## Tools and Technologies

- Python
- Pandas
- Matplotlib
- Visual Studio Code
## Preliminary Findings

### 1. Dataset Overview

The downloaded dataset contains 6,488 records of exoplanets.

### 2. Discovery Methods

The most frequently recorded discovery methods are:

- Transit: 4,803
- Radial Velocity: 1,207
- Microlensing: 296
- Imaging: 99

The transit method accounts for the largest number of records in this dataset.

### 3. Planetary Radius Analysis

Out of 6,488 records, 6,438 contain available planetary radius measurements.

Statistical summary:

- Mean radius: 5.87 Earth radii
- Median radius: 2.87 Earth radii
- Minimum radius: 0.31 Earth radii
- Maximum radius: 87.21 Earth radii

The mean being greater than the median suggests a right-skewed radius distribution.

### 4. Data Quality

- Missing planet names: 0
- Missing discovery methods: 0
- Missing discovery years: 0
- Missing radius measurements: 50
- Duplicate planet names: 0
- Zero or negative radius measurements: 0

Missing radius measurements were excluded from radius-specific analysis rather than replaced with zero.

### 5. Limitations

The dataset represents a particular download snapshot of the NASA Exoplanet Archive.

The distribution of recorded exoplanets is affected by observational methods and detection biases. Therefore, the dataset should not be interpreted as a complete or unbiased representation of all planets in the universe.
## Data Visualisations

### 1. Exoplanet Discoveries by Year
![Exoplanet Discoveries by Year](exoplanet_discoveries_by_year.png)

### 2. Exoplanet Discovery Methods
![Exoplanet Discovery Methods](exoplanet_discovery_method.pn.png)

### 3. Planet Radius by Discovery Method
![Planet Radius by Discovery Method](exoplanet_radius_by_method.png)

### 4. Exoplanet Radius vs Discovery Year
![Exoplanet Radius vs Discovery Year](exoplanet_radius_vs_year.png)

### 5. Distribution of Exoplanet Sizes
![Distribution of Exoplanet Sizes](exoplanet_size_distribution.png)
## Conclusion

This project provided an opportunity to explore exoplanet data using Python and statistical analysis. The analysis revealed patterns in discovery methods, discovery years, and planetary radius measurements.

It also highlighted the importance of data quality, missing values, and observational biases when interpreting astronomical datasets.

The project demonstrates how Python can be used to investigate real-world astronomical data and communicate scientific findings through visualisations.