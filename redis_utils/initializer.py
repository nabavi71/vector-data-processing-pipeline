import os
from model_utils.models import RedisConfig
from redis_utils.redis_utils import RedisUtils


redis_connect = RedisUtils()

redis_cache_config = RedisConfig(
	user=os.environ.get("REDIS_CACHE_USERNAME") or None,
	password=os.environ.get("REDIS_CACHE_PASSWORD") or None,
	host=os.environ.get("REDIS_CACHE_HOST"),
	port=os.environ.get("REDIS_CACHE_PORT"),
	name=os.environ.get("REDIS_CACHE_DB"))


redis_connect.connect(redis_config=redis_cache_config)