import pandas as pd
import numpy as np

def analyze_data():
    # Step 1: Load cleaned data
    df = pd.read_csv("data/cleaned_trends.csv")

    print("📂 Data Loaded")
    print(df.head())

    # Step 2: Basic Info
    print("\n📊 Dataset Info:")
    print(df.info())

    # Step 3: Summary Statistics
    print("\n📈 Summary Statistics:")
    print(df.describe())

    # Step 4: Category-wise count
    print("\n📌 Stories per Category:")
    print(df["category"].value_counts())

    # Step 5: Average score per category
    print("\n⭐ Average Score per Category:")
    avg_score = df.groupby("category")["score"].mean()
    print(avg_score)

    # Step 6: Top 10 stories by score
    print("\n🔥 Top 10 Stories:")
    top10 = df.sort_values(by="score", ascending=False).head(10)
    print(top10[["title", "category", "score"]])

    # Step 7: Correlation (NumPy concept)
    print("\n🔗 Correlation between Score & Comments:")
    correlation = np.corrcoef(df["score"], df["num_comments"])
    print(correlation)

    # Step 8: Most active authors
    print("\n👤 Top Authors:")
    top_authors = df["author"].value_counts().head(5)
    print(top_authors)

    # Step 9: Best posting hour
    df["collected_at"] = pd.to_datetime(df["collected_at"])
    df["hour"] = df["collected_at"].dt.hour

    print("\n⏰ Best Hour (Avg Score):")
    best_hour = df.groupby("hour")["score"].mean().sort_values(ascending=False)
    print(best_hour.head())

    # Step 10: Save analysis results (optional)
    summary = {
        "total_stories": len(df),
        "avg_score": df["score"].mean(),
        "avg_comments": df["num_comments"].mean()
    }

    print("\n📊 Summary:")
    print(summary)

    return df


if __name__ == "__main__":
    analyze_data()