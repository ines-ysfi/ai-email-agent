import chromadb
import google.generativeai as genai
import os

from dotenv import load_dotenv  # <-- Add this

load_dotenv()  # Loads variables from .env
genai.configure(api_key=os.getenv("GENAI_API_KEY"))

client = chromadb.Client()
collection = client.get_or_create_collection("emails")

def get_embedding(text):
    response = genai.embed_content(
        model="gemini-embedding-001",
        content=text
    )
    return response["embedding"]

def store_email(email):
    existing = collection.get(ids=[email["id"]])

    # If email already exists → return its metadata
    if existing and len(existing["ids"]) > 0:
        print(f"Email {email['id']} already exists.")
        return existing["metadatas"][0]

    content = email["subject"] + "\n" + email["body"]
    embedding = get_embedding(content)

    metadata = {
        "classification": ""
    }

    collection.add(
        documents=[content],
        embeddings=[embedding],
        ids=[email["id"]],
        metadatas=[metadata]
    )

    print(f"Stored email {email['id']}.")
    return metadata

def update_classification(email_id, classification):
    collection.update(
        ids=[email_id],
        metadatas=[{"classification": classification}]
    )


def search_similar(query, k=3):
    query_embedding = get_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=k
    )

    return results["documents"][0]