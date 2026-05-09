import pandas as pd

def create_chart_payload(df):

    if df is None or df.empty:
        return None

    # FIND NUMERIC COLUMNS

    numeric_columns = df.select_dtypes(
        include=["number"]
    ).columns.tolist()

    if not numeric_columns:
        return None

    # USE FIRST NUMERIC COLUMN AS Y-AXIS

    value_column = numeric_columns[0]

    # FIND BEST TEXT COLUMN FOR X-AXIS

    label_column = None

    for col in df.columns:

        if col != value_column:

            if df[col].dtype == "object":
                label_column = col
                break

    # FALLBACK

    if label_column is None:
        label_column = df.columns[0]

    return {
        "chart_type": "bar",

        "labels": df[label_column]
        .astype(str)
        .tolist(),

        "values": df[value_column]
        .tolist(),

        "x_label": label_column,

        "y_label": value_column
    }