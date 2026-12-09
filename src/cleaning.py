
import pandas as pd


def clean_data(df, date_columns=None, id_columns=None):
    """
    Clean a dataset and return the cleaned data and a cleaning log.

    Checks:
    - Duplicate rows
    - Missing values
    - Invalid dates
    - Duplicate identifiers
    """

    clean_df = df.copy()
    cleaning_log = []

    original_rows = len(clean_df)

    # 1. Remove duplicate rows
    duplicates = clean_df.duplicated().sum()
    clean_df = clean_df.drop_duplicates()

    cleaning_log.append({
        "step": "Remove duplicate rows",
        "rows_affected": int(duplicates),
        "rows_remaining": len(clean_df)
    })

    # 2. Handle missing values
    missing_before = int(clean_df.isna().sum().sum())

    for column in clean_df.columns:
        if pd.api.types.is_numeric_dtype(clean_df[column]):
            clean_df[column] = clean_df[column].fillna(
                clean_df[column].median()
            )
        else:
            clean_df[column] = clean_df[column].fillna("Unknown")

    cleaning_log.append({
        "step": "Handle missing values",
        "rows_affected": missing_before,
        "rows_remaining": len(clean_df)
    })

    # 3. Convert date columns and remove invalid dates
    if date_columns:
        for column in date_columns:
            clean_df[column] = pd.to_datetime(
                clean_df[column], errors="coerce"
            )

            invalid_dates = int(clean_df[column].isna().sum())
            clean_df = clean_df.dropna(subset=[column])

            cleaning_log.append({
                "step": f"Remove invalid dates in {column}",
                "rows_affected": invalid_dates,
                "rows_remaining": len(clean_df)
            })

    # 4. Check duplicate identifiers
    if id_columns:
        for column in id_columns:
            duplicate_ids = int(clean_df[column].duplicated().sum())

            cleaning_log.append({
                "step": f"Check duplicate IDs in {column}",
                "rows_affected": duplicate_ids,
                "rows_remaining": len(clean_df)
            })

    cleaning_log.append({
        "step": "Final cleaning summary",
        "rows_affected": original_rows - len(clean_df),
        "rows_remaining": len(clean_df)
    })

    return clean_df, pd.DataFrame(cleaning_log)
