# Prodigy InfoTech Data Science Internship – Task 04

## Sentiment Analysis

### Task Description

Analyze and visualize sentiment patterns in social media data to understand public opinion and attitudes towards specific topics or brands.

## Objective

The objective of this project is to analyze social media data and identify sentiment patterns across different topics and brands.

The analysis focuses on Positive, Negative, Neutral, and Irrelevant sentiments and explores how sentiment varies across different topics and brands.

## Dataset

The dataset used for this project is the Twitter Training Dataset provided by Prodigy InfoTech.

Dataset file: twitter_training.csv

The dataset contains Tweet ID, Entity or Topic, Sentiment, and Tweet text.

## Technologies Used

- Python
- Pandas
- Matplotlib
- Seaborn
- VS Code
- Git
- GitHub

## Project Structure

PRODIGY_DS_04/
│
├── data/
│   └── twitter_training.csv
│
├── images/
│   ├── sentiment_distribution.png
│   ├── sentiment_percentage.png
│   ├── top_entities.png
│   ├── sentiment_by_entity.png
│   └── sentiment_heatmap.png
│
├── Task4.py
├── README.md
├── requirements.txt
├── .gitignore
└── venv/

## Methodology

1. Loaded the Twitter training dataset.
2. Assigned appropriate column names to the dataset.
3. Cleaned the dataset.
4. Removed duplicate records.
5. Removed rows containing missing values.
6. Cleaned the Entity, Sentiment, and Tweet columns.
7. Analyzed the overall sentiment distribution.
8. Calculated the percentage of each sentiment category.
9. Identified the top topics and brands.
10. Analyzed sentiment patterns across the top entities.
11. Created visualizations to understand sentiment patterns.
12. Identified the dominant sentiment for different entities.

## Visualizations

The project generates five visualizations:

1. Sentiment Distribution – Shows the number of tweets belonging to each sentiment category.
2. Sentiment Percentage – Shows the percentage distribution of different sentiment categories.
3. Top 10 Topics / Brands – Shows the topics or brands with the highest number of tweets.
4. Sentiment by Entity – Compares sentiment patterns across the top topics and brands.
5. Sentiment Heatmap – Shows sentiment patterns across different topics and brands.

## Results

The analysis provides insights into public opinion expressed through social media data. It helps identify the overall sentiment distribution, frequently discussed topics and brands, differences in sentiment across topics, and the dominant sentiment associated with different entities.

## How to Run the Project

Open PowerShell and navigate to the project folder:

cd D:\PRODIGY_DS_04

Activate the virtual environment:

.\venv\Scripts\Activate.ps1

Install the required libraries:

pip install -r requirements.txt

Run the Python program:

python Task4.py

The generated visualizations will be saved inside the images folder.

## Internship Information

Organization: Prodigy InfoTech

Program: Data Science Internship

Task: Task 04 – Sentiment Analysis

## Author

Preeti Madiwalar

GitHub: https://github.com/preetimadiwalar

## Conclusion

This project demonstrates the use of Python-based data analysis and visualization techniques to explore sentiment patterns in social media data. The analysis provides insights into public opinion and attitudes toward different topics and brands.