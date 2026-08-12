import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# -----------------------------------------
# Prodigy InfoTech Data Science Internship
# Task 04 - Sentiment Analysis
# -----------------------------------------

# File paths
DATA_FILE = "data/twitter_training.csv"
IMAGE_DIR = "images"

# Create images folder if it does not exist
os.makedirs(IMAGE_DIR, exist_ok=True)

# -----------------------------------------
# 1. Load Dataset
# -----------------------------------------

columns = ["ID", "Entity", "Sentiment", "Tweet"]

df = pd.read_csv(
    DATA_FILE,
    header=None,
    names=columns
)

print("=" * 60)
print("PRODIGY INFOTECH - DATA SCIENCE INTERNSHIP")
print("TASK 04 - SENTIMENT ANALYSIS")
print("=" * 60)

print("\nDataset loaded successfully!")
print("Dataset shape:", df.shape)

print("\nFirst 5 rows:")
print(df.head())

# -----------------------------------------
# 2. Data Cleaning
# -----------------------------------------

print("\n" + "=" * 60)
print("DATA CLEANING")
print("=" * 60)

# Remove duplicate rows
before_duplicates = len(df)
df = df.drop_duplicates()
after_duplicates = len(df)

print("Duplicate rows removed:", before_duplicates - after_duplicates)

# Remove rows with missing values
before_missing = len(df)
df = df.dropna(subset=["Entity", "Sentiment", "Tweet"])
after_missing = len(df)

print("Rows with missing values removed:", before_missing - after_missing)

# Remove extra spaces from text columns
df["Entity"] = df["Entity"].astype(str).str.strip()
df["Sentiment"] = df["Sentiment"].astype(str).str.strip()
df["Tweet"] = df["Tweet"].astype(str).str.strip()

print("Cleaned dataset shape:", df.shape)

# -----------------------------------------
# 3. Sentiment Distribution
# -----------------------------------------

sentiment_counts = df["Sentiment"].value_counts()

print("\n" + "=" * 60)
print("SENTIMENT DISTRIBUTION")
print("=" * 60)

print(sentiment_counts)

# Bar chart
plt.figure(figsize=(8, 5))

sns.barplot(
    x=sentiment_counts.index,
    y=sentiment_counts.values
)

plt.title("Sentiment Distribution")
plt.xlabel("Sentiment")
plt.ylabel("Number of Tweets")
plt.tight_layout()

plt.savefig(
    os.path.join(IMAGE_DIR, "sentiment_distribution.png"),
    dpi=300
)

plt.close()

# -----------------------------------------
# 4. Sentiment Percentage
# -----------------------------------------

sentiment_percentage = (
    df["Sentiment"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

print("\nSentiment percentage:")
print(sentiment_percentage)

# Pie chart
plt.figure(figsize=(7, 7))

plt.pie(
    sentiment_counts.values,
    labels=sentiment_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Percentage of Tweets by Sentiment")
plt.tight_layout()

plt.savefig(
    os.path.join(IMAGE_DIR, "sentiment_percentage.png"),
    dpi=300
)

plt.close()

# -----------------------------------------
# 5. Top Entities / Topics
# -----------------------------------------

entity_counts = df["Entity"].value_counts().head(10)

print("\n" + "=" * 60)
print("TOP 10 ENTITIES / TOPICS")
print("=" * 60)

print(entity_counts)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=entity_counts.values,
    y=entity_counts.index
)

plt.title("Top 10 Topics / Brands by Number of Tweets")
plt.xlabel("Number of Tweets")
plt.ylabel("Topic / Brand")
plt.tight_layout()

plt.savefig(
    os.path.join(IMAGE_DIR, "top_entities.png"),
    dpi=300
)

plt.close()

# -----------------------------------------
# 6. Sentiment by Top Entities
# -----------------------------------------

top_entities = df["Entity"].value_counts().head(10).index

entity_sentiment = (
    df[df["Entity"].isin(top_entities)]
    .groupby(["Entity", "Sentiment"])
    .size()
    .unstack(fill_value=0)
)

print("\n" + "=" * 60)
print("SENTIMENT BY TOP ENTITIES")
print("=" * 60)

print(entity_sentiment)

plt.figure(figsize=(12, 7))

entity_sentiment.plot(
    kind="bar",
    figsize=(12, 7)
)

plt.title("Sentiment Patterns Across Top 10 Topics / Brands")
plt.xlabel("Topic / Brand")
plt.ylabel("Number of Tweets")
plt.xticks(rotation=45, ha="right")
plt.legend(title="Sentiment")
plt.tight_layout()

plt.savefig(
    os.path.join(IMAGE_DIR, "sentiment_by_entity.png"),
    dpi=300
)

plt.close()

# -----------------------------------------
# 7. Sentiment Heatmap
# -----------------------------------------

plt.figure(figsize=(12, 7))

sns.heatmap(
    entity_sentiment,
    annot=True,
    fmt="d",
    cmap="YlGnBu"
)

plt.title("Sentiment Heatmap for Top 10 Topics / Brands")
plt.xlabel("Sentiment")
plt.ylabel("Topic / Brand")
plt.tight_layout()

plt.savefig(
    os.path.join(IMAGE_DIR, "sentiment_heatmap.png"),
    dpi=300
)

plt.close()

# -----------------------------------------
# 8. Most Common Sentiment for Each Entity
# -----------------------------------------

dominant_sentiment = (
    df.groupby("Entity")["Sentiment"]
    .agg(lambda x: x.value_counts().idxmax())
)

print("\n" + "=" * 60)
print("DOMINANT SENTIMENT BY ENTITY")
print("=" * 60)

print(dominant_sentiment.head(20))

# -----------------------------------------
# 9. Final Summary
# -----------------------------------------

print("\n" + "=" * 60)
print("ANALYSIS COMPLETED")
print("=" * 60)

print("Total tweets analyzed:", len(df))
print("Number of unique entities:", df["Entity"].nunique())
print("Number of sentiment categories:", df["Sentiment"].nunique())

print("\nGenerated visualizations:")

for file in os.listdir(IMAGE_DIR):
    if file.endswith(".png"):
        print("-", file)

print("\nTask 04 completed successfully!")