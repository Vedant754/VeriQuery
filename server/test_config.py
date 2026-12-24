
from app.core.config import settings

print("Application:", settings.APP_NAME)
print("Environment:", settings.APP_ENV)
print("Database:", settings.POSTGRES_HOST)
print("Database URL configured:", bool(settings.POSTGRES_PASSWORD))
print("Redis:", settings.REDIS_HOST)
print("Kafka:", settings.KAFKA_BOOTSTRAP_SERVERS)
print("Ollama:", settings.OLLAMA_BASE_URL)
