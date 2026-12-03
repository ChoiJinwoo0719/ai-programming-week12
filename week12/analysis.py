import pandas as pd


def 정제(df):
    df = df.copy()
    df = df.dropna(subset=["점수"])
    df = df.drop_duplicates()
    for col in ["반", "과목"]:
        df[col] = df[col].astype(str).str.strip()
    df["점수"] = pd.to_numeric(df["점수"], errors="coerce")
    df = df[(df["점수"] >= 0) & (df["점수"] <= 100)]
    df["점수"] = df["점수"].astype(int)
    return df.reset_index(drop=True)


def 반별평균(df):
    return df.groupby("반")["점수"].mean()