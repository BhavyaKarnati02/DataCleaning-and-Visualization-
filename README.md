# Data Cleaning and Visualization Project

## Overview

This project focuses on cleaning, preprocessing, and visualizing a real-world layoffs dataset. The objective is to transform raw data into meaningful insights through data cleaning and exploratory data analysis using Python.

## Dataset

The dataset contains information about company layoffs, including:

* Company Name
* Location
* Industry
* Total Employees Laid Off
* Percentage Laid Off
* Funding Raised
* Country
* Date of Layoffs

## Technologies Used

* Python
* Pandas
* Matplotlib
* NumPy

## Data Cleaning Process

### Missing Values Handling

Missing values in categorical columns were replaced with "Unknown".

Missing values in numerical columns were filled using the median value of the respective column.

### Duplicate Records

Duplicate records were identified and removed.

### Date Conversion

The date column was converted into datetime format for time-based analysis.

## Visualizations

1. Top 10 Companies by Layoffs
2. Top 10 Countries by Layoffs
3. Layoffs Over Time
4. Top 10 Industries by Layoffs

## Key Insights

Certain companies reported significantly higher layoffs than others.
The United States recorded the highest number of layoffs.
 Layoffs increased sharply during specific periods. Technology-related industries were among the most affected sectors.

## Project Structure

Data-Cleaning-Project

 dataset

 images

 report

 main.py

 visualization.py

 README.md

## Conclusion

This project demonstrates the complete workflow of data cleaning, preprocessing, visualization, and insight generation using Python.
