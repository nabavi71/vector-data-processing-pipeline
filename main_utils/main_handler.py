import json
from redis_utils.initializer import redis_connect
from weaviate_utils.initializer import (weaviate_client,
										collection_name,
										weaviate_connect,
										collection,
										start_date)
from elastic_utils.initializer import elastic_query


class MainHandler:

	def __init__(self):
		pass


	def run(self):

		redis_key = "latest_mobin_chunked_date"
		target_date = redis_connect.fetch_data(key=redis_key)
		if target_date is None:
			print("No redis key found")
			target_date = start_date
			collection.create_collection(collection_name=collection_name)


		elastic_documents = elastic_query.get_records(target_date=target_date)

		weaviate_connect.insert_data(
			client= weaviate_client,
			documents=elastic_documents,
			collection_name=collection_name)

		last_record_date = weaviate_connect.get_latest_record(
			client=weaviate_client,
			collection_name=collection_name)

		redis_connect.update_date(key=redis_key, target_date=last_record_date)

		weaviate_client.close()



