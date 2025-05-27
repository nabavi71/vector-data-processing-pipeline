from weaviate.classes.config import DataType, Property, Configure
from traceback import format_exc


class CollectionUtils:

    def __init__(self, client, config):

        self.weaviate_config = config
        self.min_chars = 50
        self.weaviate_client = client


    def create_collection(self, collection_name):

        try:
            client = self.weaviate_client

            if not client.collections.exists(collection_name):

                client.collections.create(
                    name=collection_name,
                    vectorizer_config=Configure.Vectorizer.text2vec_transformers(),
                    generative_config=Configure.Generative.cohere(),
                    description="News about types of cyber attacks on various organizations around the world",
                    properties=[
                        Property(
                            name="document_id",
                            data_type=DataType.TEXT,
                            module_config={"text2vec-transformers": {"skip": True}}
                        ),
                        Property(
                            name="chunk_id",
                            data_type=DataType.INT,
                            module_config={"text2vec-transformers": {"skip": True}}
                        ),
                        Property(
                            name="content",
                            data_type=DataType.TEXT,
                            description="Chunked text of the news documentation"
                        ),
                        Property(
                            name="original_title",
                            data_type=DataType.TEXT,
                            module_config={"text2vec-transformers": {"skip": True}}
                        ),
                        Property(
                            name="fa_title",
                            data_type=DataType.TEXT,
                            module_config={"text2vec-transformers": {"skip": True}}
                        ),
                        Property(
                            name="keywords",
                            data_type=DataType.TEXT
                        ),
                        Property(
                            name="attack_type",
                            data_type=DataType.TEXT
                        ),
                        Property(
                            name="target_location",
                            data_type=DataType.TEXT
                        ),
                        Property(
                            name="fa_target_location",
                            data_type=DataType.TEXT
                        ),
                        Property(
                            name="published_by",
                            data_type=DataType.TEXT
                        ),
                        Property(
                            name="fa_published_by",
                            data_type=DataType.TEXT
                        ),
                        Property(
                            name="chunk_lang",
                            data_type=DataType.TEXT,
                            module_config={"text2vec-transformers": {"skip": True}}
                        ),
                        Property(
                            name="chunk_start",
                            data_type=DataType.INT,
                            module_config={"text2vec-transformers": {"skip": True}}
                        ),
                        Property(
                            name="chunk_end",
                            data_type=DataType.INT,
                            module_config={"text2vec-transformers": {"skip": True}}
                        ),
                        Property(
                            name="published_at",
                            data_type=DataType.DATE
                        ),
                        Property(
                            name="created_at",
                            data_type=DataType.DATE,
                            module_config={"text2vec-transformers": {"skip": True}}
                        )
                    ]
                )
        except:
            print(f"Creating Schema Failed:\n\n{format_exc()}")


