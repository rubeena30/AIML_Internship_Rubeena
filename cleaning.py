"""Reusable cleaning logic for the Student Performance dataset."""
import numpy as np
import pandas as pd

VALID_RANGES = {
    "age": (15, 22), "Medu": (0, 4), "Fedu": (0, 4), "traveltime": (1, 4),
    "studytime": (1, 4), "failures": (0, 4), "famrel": (1, 5), "freetime": (1, 5),
    "goout": (1, 5), "Dalc": (1, 5), "Walc": (1, 5), "health": (1, 5),
    "absences": (0, 93), "G1": (0, 20), "G2": (0, 20), "G3": (0, 20),
}


def invalid_mask(df):
    """True wherever a numeric value is outside its valid range."""
    mask = pd.DataFrame(False, index=df.index, columns=df.columns)
    for col, (low, high) in VALID_RANGES.items():
        if col in df:
            mask[col] = df[col].notna() & ~df[col].between(low, high)
    return mask


def cap_outliers(series, method="iqr"):
    """Cap a numeric series with the 1.5*IQR rule or the |z| <= 3 rule."""
    if method == "iqr":
        q1, q3 = series.quantile([0.25, 0.75])
        low, high = q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1)
    elif method == "zscore":
        low = series.mean() - 3 * series.std()
        high = series.mean() + 3 * series.std()
    else:
        raise ValueError("method must be 'iqr' or 'zscore'")
    return series.clip(low, high)


def clean_data(df, outlier_method=None):
    """Return a cleaned copy of df.

    Steps: remove duplicates, turn impossible values into NaN, impute
    (median for numbers, mode for text). Absences are capped only when
    outlier_method is given, because high absences can be real.
    """
    out = df.drop_duplicates().copy()
    out = out.mask(invalid_mask(out))
    for col in out.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            out[col] = out[col].fillna(round(out[col].median())).astype(int)
        else:
            out[col] = out[col].fillna(out[col].mode()[0])
    if outlier_method is not None:
        out["absences"] = cap_outliers(out["absences"], outlier_method)
    return out.reset_index(drop=True)
