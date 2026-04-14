import pandas as pd
import numpy as np

def analyze_data():
    # Step 1: Load data
    df = pd.read_csv("data/trends_clean.csv")

    print(f"Loaded data: {df.shape}")

    # First 5 rows
    print("\nFirst 5 rows:")
    print(df.head())

    # Average values
    avg_score = df["score"].mean()
    avg_comments = df["num_comments"].mean()

    print(f"\nAverage score   : {int(avg_score)}")
    print(f"Average comments: {int(avg_comments)}")

    # -----------------------------
    # Step 2: NumPy Analysis
    # -----------------------------
    scores = df["score"].values

    print("\n--- NumPy Stats ---")
    print(f"Mean score   : {int(np.mean(scores))}")
    print(f"Median score : {int(np.median(scores))}")
    print(f"Std deviation: {int(np.std(scores))}")
    print(f"Max score    : {np.max(scores)}")
    print(f"Min score    : {np.min(scores)}")

    # Category with most stories
    category_counts = df["category"].value_counts()
    top_category = category_counts.idxmax()
    print(f"\nMost stories in: {top_category} ({category_counts.max()} stories)")

    # Most commented story
    max_comments_row = df.loc[df["num_comments"].idxmax()]
    print(f"\nMost commented story: \"{max_comments_row['title']}\" — {max_comments_row['num_comments']} comments")

    # -----------------------------
    # Step 3: Add New Columns
    # -----------------------------
    df["engagement"] = df["num_comments"] / (df["score"] + 1)
    df["is_popular"] = df["score"] > avg_score

    # -----------------------------
    # Step 4: Save CSV
    # -----------------------------
    output_file = "data/trends_analysed.csv"
    df.to_csv(output_file, index=False)

    print(f"\nSaved to {output_file}")


if __name__ == "__main__":
    analyze_data()