from model_utils.models import RedisConfig
from redis import Redis
from traceback import format_exc
import json
from datetime import datetime


class RedisUtils:

    def __init__(self):

        pass

    def connect(self, redis_config: RedisConfig):

        self.db = Redis(
            host=redis_config.host,
            port=redis_config.port,
            username=redis_config.user,
            password=redis_config.password,
            db=redis_config.name,
            decode_responses=True)

        self.pipe= self.db.pipeline()

        try:
            self.db.ping()
        except:
            print(f"Redis Connection Failed:\n\n{format_exc()}")

    def fetch_data(self, key:str) -> datetime | None:
        try:
            target_date = self.db.get(key)
            if target_date is None:
                return None

            # data = json.loads(target_date)
            if isinstance(target_date, bytes):
                target_date = target_date.decode('utf-8')

            data = datetime.fromisoformat(target_date)
        except:
            data = None
            print(f"Redis Fetching Target Date Failed:\n\n{format_exc()}")

        return data

    def update_date(self, key:str, target_date:datetime):

        try:
            self.db.set(key, target_date.isoformat())
        except:
            print(f"Redis Updating Target Date Failed:\n\n{format_exc()}")
        finally:
            self.db.save()


    def delete_date(self, key:str):
        try:
            result = self.db.delete(key)
            return result == 1
        except Exception:
            print(f"Redis Key Deletion Failed:\n\n{format_exc()}")
            return False