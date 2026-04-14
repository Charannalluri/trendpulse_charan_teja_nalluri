import pandas as pd
import os

def process_data():
    # Step 1: Load latest JSON
    files = [f for f in os.listdir("data") if f.endswith(".json")]
    if not files:
        print("❌ No JSON file found")
        return

    latest_file = sorted(files)[-1]
    filepath = os.path.join("data", latest_file)

    df = pd.read_json(filepath)

    print(f"Loaded {len(df)} stories from {filepath}")

    # Step 2: Remove duplicates
    df = df.drop_duplicates(subset="post_id")
    print(f"After removing duplicates: {len(df)}")

    # Step 3: Remove missing values
    df = df.dropna(subset=["post_id", "title", "score"])
    print(f"After removing nulls: {len(df)}")

    # Step 4: Convert data types
    df["score"] = df["score"].astype(int)
    df["num_comments"] = df["num_comments"].fillna(0).astype(int)

    # Step 5: Remove low-quality stories
    df = df[df["score"] >= 5]
    print(f"After removing low scores: {len(df)}")

    # Step 6: Clean text
    df["title"] = df["title"].str.strip()

    # Step 7: Save CSV
    output_file = "data/trends_clean.csv"
    df.to_csv(output_file, index=False)

    print(f"\nSaved {len(df)} rows to {output_file}")

    # Step 8: Category summary
    print("\nStories per category:")
    print(df["category"].value_counts())

if __name__ == "__main__":
    process_data()