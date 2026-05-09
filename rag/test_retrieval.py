from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

# load embeddings + index
embeddings = OpenAIEmbeddings()

vector_store = FAISS.load_local(
    "rag/vectorstore",
    embeddings,
    allow_dangerous_deserialization=True
)

def search(query):
    results = vector_store.similarity_search(query, k=3)

    print("\nQUERY:", query)
    print("=" * 50)

    for i, r in enumerate(results):
        print(f"\nResult {i+1}:")
        print(r.page_content[:500])  # limit output

if __name__ == "__main__":
    search("what is overfitting")
    search("gradient descent explanation")