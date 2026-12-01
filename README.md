# Real Estate Data Analysis

An exploratory analysis of the real estate dataset provided to us, answering 10 questions about property prices using Python.

## Requirements

- Python 3
- pandas
- matplotlib
- seaborn

```bash
pip install pandas matplotlib seaborn
```

## How to Run

1. Place the dataset (`data.csv`) on your machine.
2. Update the file path in `main.py` (currently `C:\Ganesh_Projects\Python_projects\data.csv`).
3. Run the script:

```bash
python main.py
```

Two scatter plots open during the run (Questions 6 and 10). Close each plot window to let the script continue.

## Dataset Columns Used

`price`, `rate_per_sqft`, `area`, `bhk_count`, `locality`, `builder_name`, `status`, `rera_approval`, `flat_type`

## Data Cleaning

- Standardised column names (trimmed spaces, lowercase, underscores)
- Removed duplicate rows, both before and after cleaning
- Removed commas from `price`, `rate_per_sqft` and `area`, then converted them to numbers
- Trimmed and lowercased `status` and `flat_type`
- Converted `rera_approval` to `True` / `False`

## Questions and Answers

### 1. Which is the costliest flat in the dataset?
**Method:** Select the row with the maximum `price`. The script reports its BHK count, locality, builder, area, price in crores, status, rate per sqft, flat type and RERA approval.
**Answer:**
The costliest flat has these details:
| Detail | Value |
|---|---|
| Configuration | 6 BHK |
| Property type | Apartment |
| Locality | Sector 42 |
| Builder | Provident Capital |
| Area | 16,500 sqft |
| Price | 122.63 Crores |
| Rate per sqft | 74,323 |
| Status | Ready to move |
| RERA approval | Not approved |

### 2. Which locality has the highest average price?
**Method:** Group by `locality` and compare mean `price`.
**Answer:** Baliawas has the highest average price.

### 3. Which locality has the highest rate per sqft?
**Method:** Group by `locality` and compare mean `rate_per_sqft`.
**Answer:** Sector 42 has the highest average rate per sqft.

### 4. Do ready-to-move properties cost more than under-construction properties?
**Method:** Compare the mean `price` of the two `status` groups.
**Answer:** Yes. Ready-to-move properties cost more on average than under-construction properties.

### 5. Do RERA-approved properties command a price premium?
**Method:** Compare the mean `price` of RERA-approved and non-approved properties.
**Answer:** No. RERA-approved properties do not command a price premium on average.

### 6. How does area (sqft) impact property price?
**Method:** Scatter plot of `area` against `price`.
**Answer:** Based on our visual reading of the scatter plot, area does not affect price.

### 7. Which BHK configuration is the most expensive on average?
**Method:** Group by `bhk_count` and compare mean `price`.
**Answer:** 7 BHK is the most expensive configuration on average.

### 8. Which property type (Apartment, Floor, Plot, Penthouse) is the costliest?
**Method:** Group by `flat_type` and compare mean `price`.
**Answer:** Penthouse is the costliest property type on average.

### 9. Do certain builders or companies consistently price higher?
**Method:** Rank builders by mean `rate_per_sqft` and list the top 5.
**Answer:**
These are the top 5 builders by average rate per sqft:
| Rank | Builder | Average rate per sqft |
|---|---|---|
| 1 | Bob vennikal | 100,271.00 |
| 2 | Vinit tomar | 96,285.40 |
| 3 | JP Groups | 95,057.00 |
| 4 | Dream Home Realty | 92,362.13 |
| 5 | Alpine Real estate | 79,999.24 |

### 10. Are larger homes always more expensive per square foot?
**Method:** Scatter plot of `area` against `rate_per_sqft`.
**Answer:** No. Based on our visual reading of the scatter plot, larger homes are not always more expensive per square foot.

## Limitations

- Comparisons use averages, which a few very expensive properties can skew.
- Groups with very few listings (a locality or builder) can rank at the top.
