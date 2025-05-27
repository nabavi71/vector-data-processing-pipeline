from weaviate.classes.init import Auth
from model_utils.models import WeaviateConfig
import weaviate
from traceback import format_exc
from weaviate_utils.text_normalizer import TextNormalizer
from weaviate_utils.text_chunker import TextChunker
from weaviate.collections.classes.grpc import Sort
from weaviate.collections.classes.filters import Filter



class QueryUtils:

    def __init__(self):
        self.batch_size = 100
        self.normalizer = TextNormalizer()
        self.chunker = TextChunker(chunk_size=200, overlap=100)

    def connect(self, weaviate_config: WeaviateConfig):

        weaviate_config = weaviate_config
        if weaviate_config.api_key:
            auth_config = Auth.api_key(weaviate_config.api_key)
        else:
            auth_config = None

        try:
            client = weaviate.connect_to_local(
                host=weaviate_config.host,
                port=weaviate_config.port,
                auth_credentials=auth_config)
            return client

        except:
            print(f"Weaviate Connection Failed:\n\n{format_exc()}")


    def exist_data(self,
                   weaviate_client,
                   collection_name: str,
                   key_name: str,
                   document_id: str):

        exist_flag = False

        try:
            collection = weaviate_client.collections.get(
                name=collection_name)

            existing_data = collection.query.fetch_objects(
                filters=Filter.by_property(key_name).equal(document_id))

            if existing_data.objects:
                exist_flag = True

        except:
            print(f"Weaviate Search Failed:\n\n{format_exc()}")

        return exist_flag


    def insert_data(self, client, collection_name, documents:list):

        collection = client.collections.get(name=collection_name)

        with collection.batch.fixed_size(batch_size=self.batch_size):
            for index, record in enumerate(documents):
                try:
                    doc_id = record.get("id")
                    exist_flag = self.exist_data(
                        weaviate_client=client,
                        collection_name=collection_name,
                        key_name="document_id",
                        document_id=doc_id)
                    if exist_flag is False:
                        org_title = record.get("original_title")
                        cleaned_org_title = self.normalizer.normalize_content(org_title)

                        fa_title = record.get("fa_title")
                        cleaned_fa_title = self.normalizer.normalize_content(fa_title)
                        metadata = {
                            "document_id": record.get("id"),
                            "original_title": cleaned_org_title,
                            "fa_title": cleaned_fa_title,
                            "target_location": record.get("target_location"),
                            "fa_published_by": record.get("fa_published_by"),
                            "published_at": self.normalizer.to_rfc3339(record.get("published_at")),
                            "created_at": self.normalizer.to_rfc3339(record.get("created_at"))
                        }
                        keywords = ", ".join(record.get("keywords", []))
                        cleaned_keywords = self.normalizer.normalize_keywords(keywords)

                        org_content = record.get("original_summary")
                        cleaned_org_content = self.normalizer.normalize_content(org_content)

                        org_chunks = self.chunker.chunk_paragraph(cleaned_org_content)

                        chunk_id = 1
                        if org_chunks:
                            for chunk in org_chunks:
                                try:
                                    metadata["chunk_lang"] = "En_chunk"
                                    metadata["chunk_id"] = chunk_id
                                    metadata["chunk_start"] = chunk["start"]
                                    metadata["chunk_end"] = chunk["end"]
                                    properties = {
                                        "content": f"{cleaned_org_title} \n\n {chunk['text']} \n\n news keywords: {cleaned_keywords} \n\n attack type: {record.get('attack_type_qa_technique')} \n\n target location: {record.get('target_location')}",
                                        "keywords": cleaned_keywords,
                                        "attack_type": record.get('attack_type_qa_technique'),
                                        "fa_target_location": record.get("fa_target_location"),
                                        "published_by": record.get("published_by"),
                                        **metadata
                                    }
                                    collection.data.insert(properties=properties)
                                    chunk_id += 1
                                except Exception as e:
                                    print(f"Failed at org_chunk insertion: {e}")
                                    continue
                        elif cleaned_org_title:
                            try:
                                metadata["chunk_lang"] = "En_chunk"
                                metadata["chunk_id"] = chunk_id
                                metadata["chunk_start"] = chunk["start"]
                                metadata["chunk_end"] = chunk["end"]
                                properties = {
                                    "content": f"{cleaned_org_title} \n\n news keywords: {cleaned_keywords} \n\n attack type: {record.get('attack_type_qa_technique')} \n\n target location: {record.get('target_location')}",
                                    "keywords": cleaned_keywords,
                                    "attack_type": record.get('attack_type_qa_technique'),
                                    "fa_target_location": record.get("fa_target_location"),
                                    "published_by": record.get("published_by"),
                                    **metadata
                                }
                                collection.data.insert(properties=properties)
                            except Exception as e:
                                print(f"Failed at org_title insertion: {e}")
                                continue

                        else:
                            print("original chunks is empty!")


                        fa_content = record.get("fa_summary")
                        cleaned_fa_content = self.normalizer.normalize_content(fa_content)
                        fa_chunks = self.chunker.chunk_paragraph(cleaned_fa_content)

                        chunk_id = 1
                        if fa_chunks:
                            for chunk in fa_chunks:
                                try:
                                    metadata["chunk_lang"] = "Fa_chunk"
                                    metadata["chunk_id"] = chunk_id
                                    metadata["chunk_start"] = chunk["start"]
                                    metadata["chunk_end"] = chunk["end"]
                                    properties = {
                                        "content": f"{cleaned_fa_title} \n\n {chunk['text']} \n\n کلمات کلیدی خبر: {cleaned_keywords} \n\n نوع حمله: {record.get('attack_type_qa_technique')} \n\n کشور مورد هدف: {record.get('fa_target_location')}",
                                        "keywords": cleaned_keywords,
                                        "attack_type": record.get('attack_type_qa_technique'),
                                        "fa_target_location": record.get("fa_target_location"),
                                        "published_by": record.get("published_by"),
                                        **metadata
                                    }
                                    collection.data.insert(properties=properties)
                                    chunk_id += 1
                                except Exception as e:
                                    print(f"Failed at fa_chunk insertion: {e}")
                                    continue

                        elif cleaned_fa_title:
                            try:
                                metadata["chunk_lang"] = "Fa_chunk"
                                metadata["chunk_id"] = chunk_id
                                metadata["chunk_start"] = chunk["start"]
                                metadata["chunk_end"] = chunk["end"]
                                properties = {
                                    "content": f"{cleaned_fa_title} \n\n کلمات کلیدی خبر: {cleaned_keywords} \n\n نوع حمله: {record.get('attack_type_qa_technique')} \n\n کشور مورد هدف: {record.get('fa_target_location')}",
                                    "keywords": cleaned_keywords,
                                    "attack_type": record.get('attack_type_qa_technique'),
                                    "fa_target_location": record.get("fa_target_location"),
                                    "published_by": record.get("published_by"),
                                    **metadata
                                }
                                collection.data.insert(properties=properties)
                            except Exception as e:
                                print(f"Failed at fa_title insertion: {e}")
                                continue

                        else:
                            print("persian chunks is empty!")

                except Exception as e:
                    print(f"Failed at row {index}: {e}")


    def get_latest_record(self, client, collection_name: str):
        collection = client.collections.get(collection_name)

        results = collection.query.fetch_objects(
            limit=1,
            sort=Sort.by_property("created_at", ascending=False)
        )

        if results.objects:
            last_date = results.objects[0].properties["created_at"]
            return last_date
        else:
            return None