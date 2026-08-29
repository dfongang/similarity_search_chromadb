"""
Implement the similarity seach across a collection of multiple recipes.
ChromaDB is used as the vector database
"""

import chromadb
from chromadb.utils import embedding_functions

from pathlib import Path
from load_data import load_data


# Use SentenceTransformers to define the embedding function
embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

# Create an instance of Chroma Client to interact with the Chroma DB
client = chromadb.Client()

# Define the collection name
collection_name = "recipes_collection"

# Create a collection in the Chroma DB
def create_recipes_collection():

    collection = client.create_collection(
        name=collection_name,
        metadata={"description":"A collection to store recipes data"},
        configuration={
            "hnsw": {"space": "cosine"},
            "embedding_function":embedding_function
        },
    )

    print(f"Collection successfully created: {collection_name}")
    return collection


# Insert recipes documents within a collection
# ChromaDB will automatically generate embeddings using the configured embedding function
def insert_documents(data:list, source:str, collection:chromadb.Collection):

    ids = [f"{source[:-5]}_{index+1}" for index in range(len(data))]
    collection.add(
        documents=data,
        metadatas=[{"source": source, "category": "recipes"} for _ in range(len(data))],
        ids=ids
    )
    print(f"Collection: {len(data)} documents added to: {collection.name}, source: {source}")

def perform_similarity_search(query:list, collection : chromadb.Collection):

    try:
        results = collection.query(
            query_texts=query,
            n_results=3,
        )
        return results
    except Exception as error:
        print(f"Error in perform_similarity_search: {error}")
        return None

def main():

    try:
        # Create the collection to stores recipes data
        collection = create_recipes_collection()
        # Load and insert all data 
        for file in Path("data").glob("*.json"):
            # Load data
            data = load_data(file)
            source = file.name
            # insert data
            insert_documents(data, source, collection)

        # Retrieve all items (documents) from the collection
        all_items = collection.get()
        print("Collection contents:")
        print(f"Number of documents: {len(all_items['documents'])}")

        # Perform a query to search for the most similar documents
        query_term = ["pepper", "ginger", "peanuts"]
        results = perform_similarity_search(query=query_term, collection=collection)
        # print(f"Results for the query: {str(query_term)}")
        # print(results)

        # Display the results
        if not results or not results['ids'] or len(results['ids'][0]) == 0:
            # No similar documents found
            print(f"No similar documents found for the query: {query_term}")
            return
        for query_num in range(len(query_term)):
            print(f"Similar documents to: {query_term[query_num]}:")
            for id, document, metadata, distance in zip(
                results['ids'][query_num],
                results['documents'][query_num],
                results['metadatas'][query_num],
                results['distances'][query_num],
            ):
                if not document:
                    print(f"ID:                   {id}")
                    print(f"Document:             Document not available")
                    print(f"Source:               {metadata['source']}")
                    print(f"Distance:             {distance}")
                    print()
                else:
                    print(f"ID:                   {id}")
                    print(f"Document:             {document}")
                    print(f"Source:               {metadata['source']}")
                    print(f"Distance:             {distance}")
                    print()
            
            

    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()