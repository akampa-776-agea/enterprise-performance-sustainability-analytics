from pathlib import Path

import pandas as pd


class DataLoader:
    """
    Loads enterprise assessment datasets from CSV and Excel files.
    """

    SUPPORTED_FORMATS = {".csv", ".xlsx", ".xls"}

    def load_data(self, file_path: str, sheet_name=0) -> pd.DataFrame:
        """
        Load a CSV or Excel file into a Pandas DataFrame.
        """

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"File not found: {file_path}"
            )

        if path.suffix.lower() not in self.SUPPORTED_FORMATS:
            raise ValueError(
                "Unsupported file format. Use CSV or Excel."
            )

        if path.suffix.lower() == ".csv":
            data = pd.read_csv(path)

        else:
            data = pd.read_excel(
                path,
                sheet_name=sheet_name
            )

        if data.empty:
            raise ValueError("The uploaded dataset is empty.")

        return data

    @staticmethod
    def standardize_columns(data: pd.DataFrame) -> pd.DataFrame:
        """
        Standardize column names for consistent processing.
        """

        standardized_data = data.copy()

        standardized_data.columns = (
            standardized_data.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_", regex=False)
        )

        return standardized_data