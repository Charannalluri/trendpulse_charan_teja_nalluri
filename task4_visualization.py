import pandas as pd
import matplotlib.pyplot as plt
import os

def shorten_title(title):
    return title[:50] + "..." if len(title) > 50 else title

def visualize_data():
    # Step 1: Load data
    df = pd.read_csv("data/trends_analysed.csv")

    # Step 2: Create outputs folder
    os.makedirs("outputs", exist_ok=True)

    # -----------------------------
    # Chart 1: Top 10 Stories
    # -----------------------------
    top10 = df.sort_values(by="score", ascending=False).head(10)
    top10["short_title"] = top10["title"].apply(shorten_title)

    plt.figure()
    plt.barh(top10["short_title"], top10["score"])
    plt.title("Top 10 Stories by Score")
    plt.xlabel("Score")
    plt.ylabel("Title")
    plt.savefig("outputs/chart1_top_stories.png")
    plt.close()

    # -----------------------------
    # Chart 2: Category Count
    # -----------------------------
    category_counts = df["category"].value_counts()

    plt.figure()
    category_counts.plot(kind="bar", color=["red", "blue", "green", "orange", "purple"])
    plt.title("Stories per Category")
    plt.xlabel("Category")
    plt.ylabel("Count")
    plt.savefig("outputs/chart2_categories.png")
    plt.close()

    # -----------------------------
    # Chart 3: Scatter Plot
    # -----------------------------
    plt.figure()

    popular = df[df["is_popular"] == True]
    not_popular = df[df["is_popular"] == False]

    plt.scatter(popular["score"], popular["num_comments"], label="Popular")
    plt.scatter(not_popular["score"], not_popular["num_comments"], label="Not Popular")

    plt.title("Score vs Comments")
    plt.xlabel("Score")
    plt.ylabel("Comments")
    plt.legend()

    plt.savefig("outputs/chart3_scatter.png")
    plt.close()

    # -----------------------------
    # Dashboard (Bonus)
    # -----------------------------
    fig, axs = plt.subplots(1, 3, figsize=(18, 5))

    # Chart 1
    axs[0].barh(top10["short_title"], top10["score"])
    axs[0].set_title("Top Stories")

    # Chart 2
    axs[1].bar(category_counts.index, category_counts.values)
    axs[1].set_title("Categories")

    # Chart 3
    axs[2].scatter(popular["score"], popular["num_comments"], label="Popular")
    axs[2].scatter(not_popular["score"], not_popular["num_comments"], label="Not Popular")
    axs[2].set_title("Score vs Comments")

    fig.suptitle("TrendPulse Dashboard")

    plt.savefig("outputs/dashboard.png")
    plt.close()

    print("✅ All charts saved in outputs/ folder")

if __name__ == "__main__":
    visualize_data()