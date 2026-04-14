import pandas as pd
import matplotlib.pyplot as plt

def visualize_data():
    df = pd.read_csv("cleaned_data.csv")

    # Score Distribution
    plt.figure()
    plt.hist(df["score"], bins=30)
    plt.title("Score Distribution")
    plt.xlabel("Score")
    plt.ylabel("Frequency")
    plt.savefig("images/score_distribution.png")
    

    # Top 10 Stories
    top10 = df.sort_values(by="score", ascending=False).head(10)
    plt.figure()
    plt.barh(top10["title"], top10["score"])
    plt.title("Top 10 Stories")
    plt.xlabel("Score")
    plt.ylabel("Title")
    plt.savefig("images/top10_stories.png")
    

    # Score vs Comments
    plt.figure()
    plt.scatter(df["comments"], df["score"])
    plt.title("Score vs Comments")
    plt.xlabel("Comments")
    plt.ylabel("Score")
    plt.savefig("images/score_vs_comments.png")

    


    # Best Hour
    hourly_avg = df.groupby("hour")["score"].mean()
    plt.figure()
    plt.plot(hourly_avg.index, hourly_avg.values)
    plt.title("Average Score by Hour")
    plt.xlabel("Hour")
    plt.ylabel("Score")
    plt.savefig("images/best_hour.png")

    print("✅ All images saved in 'images/' folder")

    

    plt.show()


if __name__ == "__main__":
    visualize_data()