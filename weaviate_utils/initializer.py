import os
from weaviate_utils.query_utils import QueryUtils
from weaviate_utils.schema_utils import CollectionUtils
from model_utils.models import WeaviateConfig

weaviate_connect = QueryUtils()

weaviate_config = WeaviateConfig(
    host=os.environ.get("WEAVIATE_HOST"),
	port=os.environ.get("WEAVIATE_PORT"),
	api_key=os.environ.get("WEAVIATE_API_KEY"))


collection_name = "MobinChunked"
start_date = "2010-01-01"

weaviate_client = weaviate_connect.connect(weaviate_config)

collection = CollectionUtils(client=weaviate_client, config=weaviate_config)





