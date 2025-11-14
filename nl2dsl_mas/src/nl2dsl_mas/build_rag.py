import json
from nl2dsl_mas.ubml import build_schema_vector_index, schema_vector_stats, purge_vector_index, list_file_chunks


def build_rag():
    purge_vector_index(delete_storage=True)
    print(json.dumps(build_schema_vector_index(reset=True), ensure_ascii=False))
    print(json.dumps(schema_vector_stats(), ensure_ascii=False))
    print(list_file_chunks("button.schema.json", source="index", include_text=True))