import os

import redis


REDIS_HOST = os.getenv(
    "REDIS_HOST",
    "redis"
)

REDIS_PORT = int(
    os.getenv(
        "REDIS_PORT",
        "6379"
    )
)


redis_client = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    decode_responses=True
)


QUEUE_NAME = "document_processing"


def enqueue_document(document_id: int):

    redis_client.rpush(
        QUEUE_NAME,
        str(document_id)
    )
