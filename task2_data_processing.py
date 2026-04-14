import pandas as pd

def process_data():
    df = pd.read_json("hackernews.json")

    # Handle missing values
    df = df.dropna(subset=["title", "score"])

    # Fix comments column
    df["comments"] = df["comments"].fillna(0).astype(int)

    # Convert time
    df["time"] = pd.to_datetime(df["time"], unit="s")

    # Feature engineering
    df["hour"] = df["time"].dt.hour
    df["day"] = df["time"].dt.day_name()
    df["title_length"] = df["title"].apply(len)

    # Remove duplicates
    df = df.drop_duplicates()

    # Save cleaned data
    df.to_csv("cleaned_data.csv", index=False)

    print("✅ Cleaned data saved")

    return df

if __name__ == "__main__":
    df = process_data()
    print(df.head())