import os
from contextlib import contextmanager
from langgraph.checkpoint.postgres import PostgresSaver


@contextmanager
def get_postgres_checkpointer():
    db_uri = os.getenv("DATABASE_URL")
    if not db_uri:
        yield None
        return

    with PostgresSaver.from_conn_string(db_uri) as checkpointer:
        checkpointer.setup()
        yield checkpointer