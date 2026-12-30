from langchain_community.embeddings import JinaEmbeddings
from src import config

def get_embeddings_model():
    """ Returns Jina embeddings model."""
    return JinaEmbeddings(model_name=config.EMBEDDING_MODEL_NAME)