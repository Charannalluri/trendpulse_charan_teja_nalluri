import pandas as pd
import matplotlib.pyplot as plt
import os

def visualize_data():
    # Step 1: Load data
    df = pd.read_csv("data/cleaned_trends.csv")

    print("📂 Data loaded for visualization")

    # Step 2: Create images folder
    os.makedirs("images", exist_ok=True)

    # -------------------------------
    # 1. Category Distribution
    # -------------------------------
    plt.figure()
    df["category"].value_counts().plot(kind="bar")
    plt.title("Stories per Category")
    plt.xlabel("Category")
    plt.ylabel("Count")
    plt.savefig("images/category_distribution.png")
    plt.close()

    # -------------------------------
    # 2. Top 10 Stories by Score
    # -------------------------------
    top10 = df.sort_values(by="score", ascending=False).head(10)

    plt.figure()
    plt.barh(top10["title"], top10["score"])
    plt.title("Top 10 Stories by Score")
    plt.xlabel("Score")
    plt.savefig("images/top10_stories.png")
    plt.close()

    # -------------------------------
    # 3. Score vs Comments (Scatter)
    # -------------------------------
    plt.figure()
    plt.scatter(df["num_comments"], df["score"])
    plt.title("Score vs Comments")
    plt.xlabel("Number of Comments")
    plt.ylabel("Score")
    plt.savefig("images/score_vs_comments.png")
    plt.close()

    # -------------------------------
    # 4. Best Posting Hour
    # -------------------------------
    df["collected_at"] = pd.to_datetime(df["collected_at"])
    df["hour"] = df["collected_at"].dt.hour

    hourly_avg = df.groupby("hour")["score"].mean()

    plt.figure()
    plt.plot(hourly_avg.index, hourly_avg.values)
    plt.title("Average Score by Hour")
    plt.xlabel("Hour")
    plt.ylabel("Average Score")
    plt.savefig("images/best_hour.png")
    plt.close()

    print("✅ All visualizations saved in 'images/' folder")

if __name__ == "__main__":
    visualize_data()