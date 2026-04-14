import pandas as pd

def analyze_data():
    df = pd.read_csv("cleaned_data.csv")

    print("📊 Basic Info")
    print(df.describe())

    print("\n🔥 Top 10 Stories by Score")
    top10 = df.sort_values(by="score", ascending=False).head(10)
    print(top10[["title", "score"]])

    print("\n💬 Top 10 by Comments")
    top_comments = df.sort_values(by="comments", ascending=False).head(10)
    print(top_comments[["title", "comments"]])

    print("\n📅 Posts per Day")
    print(df["day"].value_counts())

    print("\n🕒 Best Hour (Avg Score)")
    print(df.groupby("hour")["score"].mean().sort_values(ascending=False))

    print("\n📈 Correlation")
    print(df[["score", "comments", "title_length"]].corr())

if __name__ == "__main__":
    analyze_data()