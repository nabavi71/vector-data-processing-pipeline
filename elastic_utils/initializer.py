import os
from model_utils.models import ElasticConfig
from elastic_utils.query_utils import QueryUtils


elastic_config = ElasticConfig(
	host = os.environ.get('ELASTIC_HOST'),
	port = os.environ.get('ELASTIC_PORT'),
	index = os.environ.get('ELASTIC_INDEX'))

elastic_query = QueryUtils(elastic_config)