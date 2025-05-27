import uuid
from traceback import format_exc
from model_utils.models import ElasticConfig
from elasticsearch import Elasticsearch, NotFoundError
from datetime import datetime, timedelta


class QueryUtils:

    def __init__(self, elastic_config):

        self.config = elastic_config


    def connect(self, config: ElasticConfig):

        self.index_name = config.index
        try:
            host = f"{config.host}:{config.port}"
            self.index = config.index
            client = Elasticsearch(host, verify_certs=False)

            if client.ping():
                return client
        except:
            print(f"Elastic Connection Failed:\n\n{format_exc()}")
            return None


    def get_records(self, target_date):

        try:
            self.es = self.connect(config=self.config)

            if isinstance(target_date, str):
                if "T" in target_date:
                    start_date = datetime.fromisoformat(target_date.replace("Z", "+00:00"))
                else:
                    start_date = datetime.strptime(target_date, "%Y-%m-%d")
            else:
                start_date = target_date

            query = {
                "query": {
                    "range": {
                        "created_at": {
                            "gte": start_date.isoformat(),
                        }
                    }
                }
            }

            all_hits = []
            response = self.es.search(index=self.index_name, body=query, size=1000, scroll='2m')
            scroll_id = response['_scroll_id']
            hits = response["hits"]["hits"]

            all_hits.extend(hits)
            while len(hits) > 0:
                response = self.es.scroll(scroll_id=scroll_id, scroll='2m')
                scroll_id = response['_scroll_id']
                hits = response["hits"]["hits"]
                all_hits.extend(hits)

            records = [hit["_source"] for hit in all_hits]

            return records

        except:
            print(f"Error fetching records: \n\n{format_exc()}")
            return []

