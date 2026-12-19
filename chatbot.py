import os
import chromadb
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from google import genai

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# Connect to Gemini
gemini_client = genai.Client(api_key=api_key)

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to ChromaDB
client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_collection(name="products")


# Retrieve relevant products
def retrieve_products(question):

    question_embedding = model.encode(question).tolist()

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=3
    )

    return results["documents"][0]


# Generate AI response
def chatbot_response(question):

    products = retrieve_products(question)

    product_context = "\n".join(products)

    prompt = f"""
    You are an e-commerce shopping assistant.

    Answer the customer using only the following product information.

    Product Information:
    {product_context}

    Customer Question:
    {question}

    If the information is unavailable, say that you cannot find
    a suitable product in the current product catalogue.
    """

    response = gemini_client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text


# Run chatbot
if __name__ == "__main__":

    print("AI E-Commerce Chatbot")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nYou: ")

        if question.lower() == "exit":
            break

        answer = chatbot_response(question)

        print("\nChatbot:", answer)