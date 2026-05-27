from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from groq import Groq 
import os
import glob
import logging

logging.basicConfig(
    filename="chat_log.txt",
    level=logging.INFO,
    format="%(asctime)s-%(message)s"
)

client=Groq(api_key="add your api key")

messages=[
    {
        "role":"system","content":"""You are a helpful tutor.
        Use previous conversation and retrieved context.
        If question is vague like "explain more",
        refer to earlier discussion."""
    }
]

all_documents=[]
pdf_files=glob.glob("*.pdf")
print("loaded PDFs:",pdf_files)

for pdf in pdf_files:
    try:
        loader=PyPDFLoader(pdf)
        docs=loader.load()
        all_documents.extend(docs)
        print(f"Loaded {pdf}")
    except Exception as e:
        print(f"Skipped {pdf}")
        print(e)


splitter=RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)
chunks=splitter.split_documents(all_documents)

embedding_model=HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

vector_db = Chroma.from_documents(
    documents=chunks,
    embedding=embedding_model,
    persist_directory="./chroma_db"
)

print("Updated DB")


def ask_rag(question):
    retrieved_chunks=vector_db.similarity_search(
        question,
        k=10
    )
    context="\n".join(
        [chunk.page_content for chunk in retrieved_chunks]
    )

    response=client.chat.completions.create(
        model="openai/gpt-oss-120b",

        messages=[
            {
                "role":"system","content":"""You are a helpful tutor.
        Use previous conversation and retrieved context.
        If question is vague like "explain more",
        refer to earlier discussion."""
            },
            {
                "role":"user","content":f"""
Context:{context}
Question:{question}
"""
            }
        ]
    )
    answer=response.choices[0].message.content
    return answer,retrieved_chunks
