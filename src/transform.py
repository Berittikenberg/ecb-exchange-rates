import pandas as pd

def clean(df):
    df = df.rename(columns={"Date": "date"})
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(axis=1, how="all")
    return df

def select_currencies(df):
    wanted = ["date", "USD", "SEK", "GBP", "JPY"]

    for col in wanted:
        if col not in df.columns:
            df[col] = None

    return df[wanted]

def calculate_means(df):
    numeric_cols = [c for c in ["USD", "SEK", "GBP", "JPY"] if c in df.columns]
    return df[numeric_cols].mean()

def transform(daily, historical):
    daily_clean = clean(daily)
    hist_clean = clean(historical)

    daily_sel = select_currencies(daily_clean)
    hist_sel = select_currencies(hist_clean)

    means = calculate_means(hist_sel)

    return daily_sel, hist_sel, means
