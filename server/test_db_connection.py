
import asyncio
import sys
from sqlalchemy import text

from app.db.session import engine


async def test_connection():
    try:
        async with engine.connect() as connection:

            result = await connection.execute(
                text("SELECT current_database()")
            )

            print("Database:", result.scalar())

            result = await connection.execute(
                text("SELECT current_user")
            )

            print("Database User:", result.scalar())

            result = await connection.execute(
                text("""
                    SELECT extversion
                    FROM pg_extension
                    WHERE extname = 'vector'
                """)
            )

            vector_version = result.scalar()

            if vector_version is None:
                raise RuntimeError(
                    "pgvector extension is not enabled"
                )

            print("pgvector Version:", vector_version)
            print("Database connection successful!")

    finally:
        await engine.dispose()


if __name__ == "__main__":
    if sys.platform == "win32":
        asyncio.run(
            test_connection(),
            loop_factory=asyncio.SelectorEventLoop
        )
    else:
        asyncio.run(test_connection())
