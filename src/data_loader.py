import pandas as pd

from src.config import settings


class DatasetLoader:
    """Loads and provides access to the Bitext dataset."""

    def __init__(self) -> None:
        self.df = pd.read_csv(settings.data_path)

    def get_dataframe(self) -> pd.DataFrame:
        """Return the full dataframe."""
        return self.df.copy()

    def get_columns(self) -> list[str]:
        """Return dataset column names."""
        return list(self.df.columns)


dataset_loader = DatasetLoader()