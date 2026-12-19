import os
import sqlite3
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

gemini_client = genai.Client(api_key=api_key) if api_key else None


def retrieve_products(question):

    connection = sqlite3.connect("products.db")
    connection.row_factory = sqlite3.Row

    try:
        products = connection.execute(
            "SELECT * FROM products"
        ).fetchall()

        keywords = question.lower().split()

        matched_products = []

        for product in products:
            product_text = " ".join(
                str(value) for value in dict(product).values()
            ).lower()

            score = sum(
                1 for word in keywords
                if len(word) > 2 and word in product_text
            )

            if score > 0:
                matched_products.append((score, dict(product)))

        matched_products.sort(
            key=lambda item: item[0],
            reverse=True
        )

        return [
            product for score, product in matched_products[:3]
        ]

    finally:
        connection.close()


def chatbot_response(question):

    if not gemini_client:
        return "Chatbot API key is not configured."

    products = retrieve_products(question)

    if not products:
        return "Sorry, I couldn't find a suitable product."

    product_context = "\n".join(
        str(product) for product in products
    )

    prompt = f"""
    You are an e-commerce shopping assistant.

    Use only the following product information.

    Products:
    {product_context}

    Customer question:
    {question}
    """

    response = gemini_client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text