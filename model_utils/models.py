from pydantic import BaseModel
from typing import Union



class ElasticConfig(BaseModel):

	host: str = "http://192.168.13.196"
	port: Union[str, int] = 9200
	index: str
	user: str = None
	password: str = None


class WeaviateConfig(BaseModel):

	host: str = "192.168.13.198"
	port: Union[str, int] = "9191"
	api_key: str = "hfz-ai-TheBert2022"


class RedisConfig(BaseModel):

	user: Union[str, None] = None
	password: Union[str, None] = None
	host: str = "localhost"
	port: Union[str, int] = 6379
	name: Union[str, int] = 0
