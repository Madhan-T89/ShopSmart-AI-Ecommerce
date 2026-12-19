
import sqlite3
import chromadb
from sentence_transformers import SentenceTransformer

# Load the AI embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Create ChromaDB client
client = chromadb.PersistentClient(path="./chroma_db")

# Create product collection
collection = client.get_or_create_collection(
    name="products"
)


# Connect to SQLite database
connection = sqlite3.connect("products.db")
cursor = connection.cursor()

cursor.execute("SELECT * FROM products")
products = cursor.fetchall()

# Convert products into text
documents = []
ids = []

for product in products:
    product_id, name, price, description, category, stock = product

    text = (
        f"Product: {name}. "
        f"Price: {price}. "
        f"Description: {description}. "
        f"Category: {category}."
    )

    documents.append(text)
    ids.append(str(product_id))


# Generate embeddings and store in ChromaDB
collection.upsert(
    ids=ids,
    documents=documents
)

connection.close()

print("Product embeddings stored successfully!")
