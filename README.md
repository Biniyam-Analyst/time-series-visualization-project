Page View Time Series Visualizer 📈
This repository contains my solution for the Page View Time Series Visualizer project.
The project involves processing and visualizing time series data from daily page views using Python.

📝 Project Overview
The goal of this analysis is to understand the growth and patterns of the freeCodeCamp community between 2016 and 2019.
By cleaning the data and creating various charts, we can identify long-term trends and seasonal variations.

🛠️ Technologies Used
Python: Core language for the analysis.

Pandas: Used for data cleaning, date-time indexing, and manipulation.

Matplotlib: Used for creating the line and bar charts.

Seaborn: Used for advanced statistical visualization (Box Plots).

🔍 Key Features & Analysis
1. Data Cleaning
To ensure the visualizations are accurate and not skewed by extreme values, I performed the following:

Filtered out days when the page views were in the top 2.5% or bottom 2.5% of the dataset.

Cleaned data represents the "core" activity of the forum.

2. Visualizations
Line Plot: Shows the daily page views from May 2016 to December 2019. It highlights the steady growth of the platform.

Bar Plot: Displays the average daily page views for each month, grouped by year.
          This helps compare year-over-year performance for specific months.

Box Plots: * Year-wise Box Plot (Trend): Visualizes how the distribution of page views has shifted upward each year.

Month-wise Box Plot (Seasonality): Shows the distribution of page views across different months to identify seasonal spikes in engagement.

🚀 Insights Gained
Consistent Growth: The Year-wise Box Plot clearly shows a strong upward trend in median page views annually.

Seasonality: Specific months show higher variance and increased activity, providing a roadmap for when community engagement is at its peak.
