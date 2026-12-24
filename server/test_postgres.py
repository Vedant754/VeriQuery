
import psycopg

from app.core.config import settings


with psycopg.connect(
    host=settings.POSTGRES_HOST,
    port=settings.POSTGRES_PORT,
    dbname=settings.POSTGRES_DB,
    user=settings.POSTGRES_USER,
    password=settings.POSTGRES_PASSWORD,
    connect_timeout=5,
) as conn:

    with conn.cursor() as cursor:

        cursor.execute(
            "SELECT current_database(), current_user"
        )

        print("Connected:", cursor.fetchone())

        cursor.execute("""
            SELECT extversion
            FROM pg_extension
            WHERE extname = 'vector'
        """)

        print("pgvector:", cursor.fetchone())

print("PostgreSQL connection successful!")
