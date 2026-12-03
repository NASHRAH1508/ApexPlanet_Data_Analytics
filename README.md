# ApexPlanet Internship – Task 1
## Data Immersion and Wrangling

### Project Overview
This project focuses on understanding, assessing, cleaning, and preparing a sales transaction dataset for analysis.

### Objective
To perform data exploration, identify data quality issues, apply necessary cleaning and transformations, and generate an analysis-ready dataset.

### Dataset Information
- Total Records: 1,000
- Original Columns: 12
- Domain: Sales Transactions
- Data Period: January 2025 – January 2026

### Tasks Performed

1. Data Access and Familiarization
2. Data Dictionary Creation
3. Missing Value Assessment
4. Duplicate Record Assessment
5. Text Consistency Validation
6. Date and Data Type Validation
7. Outlier Detection Using IQR
8. Boxplot Visualization
9. Outlier Investigation
10. Missing Value Treatment
11. Data Cleaning and Transformation
12. Final Data Quality Validation

### Key Findings
- 20 missing values in Age.
- 13 missing values in City.
- No completely duplicated rows.
- 8 repeated Order_ID occurrences beyond the first.
- 19 statistical outliers in Total_Sales.
- No invalid dates.
- No text values with leading or trailing spaces.
- All sales values match Quantity multiplied by Unit_Price.

### Data Cleaning Decisions
- Missing Age values were replaced with the median.
- Missing City values were labelled as Unknown.
- Repeated Order_ID records were retained and flagged for investigation.
- Statistical outliers were retained because their values were mathematically consistent and no confirmed data errors were established.

### Tools and Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Google Colab
- Microsoft Excel
- GitHub

### Deliverables
- Jupyter Notebook
- Data Cleaning Script
- Cleaned Dataset
- Data Dictionary
- Data Quality Report
- Outlier Report
- Outlier Investigation Report

### Conclusion
The project involved systematic data assessment, cleaning, validation, and transformation. The resulting dataset is prepared for further analysis, with unresolved identifier issues and statistical outliers documented for business verification.

**Internship Organization:** ApexPlanet Software Pvt. Ltd.
