import sqlite3

from langgraph.checkpoint.sqlite import SqliteSaver

from src.config import settings


def get_checkpointer() -> SqliteSaver:
    """
    Create or load persistent SQLite checkpoint storage.
    """

    settings.checkpoint_db_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    connection = sqlite3.connect(
        str(settings.checkpoint_db_path),
        check_same_thread=False,
    )

    checkpointer = SqliteSaver(connection)
    checkpointer.setup()

    return checkpointer