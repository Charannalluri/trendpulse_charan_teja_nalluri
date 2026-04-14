import pandas as pd
import os

def process_data():
    # Step 1: Find latest JSON file
    files = [f for f in os.listdir("data") if f.endswith(".json")]
    if not files:
        print("❌ No JSON files found in data/")
        return

    latest_file = sorted(files)[-1]
    filepath = os.path.join("data", latest_file)

    print(f"📂 Loading file: {filepath}")

    # Step 2: Load JSON
    df = pd.read_json(filepath)

    print(f"Initial shape: {df.shape}")

    # Step 3: Remove duplicates
    df = df.drop_duplicates(subset="post_id")

    # Step 4: Handle missing values
    df["score"] = df["score"].fillna(0)
    df["num_comments"] = df["num_comments"].fillna(0)
    df["author"] = df["author"].fillna("unknown")

    # Step 5: Convert data types
    df["score"] = df["score"].astype(int)
    df["num_comments"] = df["num_comments"].astype(int)

    # Step 6: Convert datetime
    df["collected_at"] = pd.to_datetime(df["collected_at"])

    # Step 7: Standardize text
    df["category"] = df["category"].str.lower()
    df["title"] = df["title"].str.strip()

    # Step 8: Feature engineering (optional but good)
    df["title_length"] = df["title"].apply(len)

    print(f"After cleaning: {df.shape}")

    # Step 9: Save CSV
    os.makedirs("data", exist_ok=True)
    output_file = "data/cleaned_trends.csv"
    df.to_csv(output_file, index=False)

    print(f"✅ Cleaned data saved to {output_file}")

    return df


if __name__ == "__main__":
    df = process_data()
    print(df.head())