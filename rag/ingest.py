from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import PyPDFLoader


# 1. Load PDF
loader = PyPDFLoader("data/course_pdfs/course.pdf")
docs = loader.load()

# 2. Chunking
splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=150
)

chunks = splitter.split_documents(docs)

# 3. Embeddings
embeddings = OpenAIEmbeddings()

# 4. Build vectorstore
vectorstore = FAISS.from_documents(chunks, embeddings)

# 5. SAVE INDEX (this is what you missed)
vectorstore.save_local("rag/vectorstore")

print("RAG index created and saved successfully.")