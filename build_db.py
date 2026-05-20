import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

chroma_client = chromadb.PersistentClient(path="./db")

collection = chroma_client.create_collection(name="mental_health")

documents = [
    "If someone feels anxious, suggest breathing exercises.",
    "If someone feels sad, validate their emotions.",
    "If someone is stressed, suggest taking breaks.",
    "If someone feels lonely, encourage reaching out to friends."
]

embeddings = model.encode(documents).tolist()

collection.add(
    documents=documents,
    embeddings=embeddings,
    ids=[str(i) for i in range(len(documents))]
)
