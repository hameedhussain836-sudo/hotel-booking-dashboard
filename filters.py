import pandas as pd

def load_data(path="data/hotel_bookings.csv"):
    df = pd.read_csv(path).drop_duplicates()

    # khali values bharo
    for col, value in {"children": 0, "agent": 0, "company": 0, "country": "Unknown"}.items():
        if col in df.columns:
            df[col] = df[col].fillna(value)
    if "meal" in df.columns:
        df["meal"] = df["meal"].replace("Undefined", "SC")

    # date columns
    for col in [c for c in df.columns if "date" in c.lower() and "arrival_date_" not in c]:
        df[col] = pd.to_datetime(df[col], errors="coerce")

    # hotel data ke liye naye columns
    if "arrival_date_year" in df.columns:
        df["arrival_date"] = pd.to_datetime(
            df["arrival_date_year"].astype(str) + "-" + df["arrival_date_month"] + "-"
            + df["arrival_date_day_of_month"].astype(str), format="%Y-%B-%d")
        df["total_guests"] = df["adults"] + df["children"] + df["babies"]
        df["total_nights"] = df["stays_in_weekend_nights"] + df["stays_in_week_nights"]
        df = df[(df["total_guests"] > 0) & (df["adr"] >= 0) & (df["adr"] < 5000)]

    return df.reset_index(drop=True)

def apply_filters(df, date_col, dates, category, multi, number, text):
    if date_col and len(dates) == 2:
        df = df[df[date_col].between(pd.Timestamp(dates[0]), pd.Timestamp(dates[1]))]
    for col, values in [category, multi]:
        if values:
            df = df[df[col].isin(values)]
    if number:
        col, low, high = number
        df = df[df[col].between(low, high)]
    if text:
        found = pd.Series(False, index=df.index)
        for col in df.select_dtypes(exclude=["number", "datetime"]).columns:
            found |= df[col].astype(str).str.contains(text, case=False, regex=False)
        df = df[found]
    return df