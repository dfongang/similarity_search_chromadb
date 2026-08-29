# Similarity Search with ChromaDB

A small Python project demonstrating **semantic similarity search** using [ChromaDB](https://www.trychroma.com/) and a Sentence Transformers embedding model.

The project loads recipe data from JSON files, stores the documents in a ChromaDB collection, generates embeddings automatically, and searches for the most semantically similar recipes.

## Features

* Load recipes from JSON files
* Automatically discover JSON files in the `data/` directory
* Generate embeddings with `all-MiniLM-L6-v2`
* Store embeddings and documents in ChromaDB
* Perform cosine similarity searches
* Display matching documents, sources, and distances

## Project Structure

```text
.
├── data/
│   ├── african_recipes.json
│   ├── asian_recipes.json
│   └── european_recipes.json
├── load_data.py
├── similarity_search.py
├── requirements.txt
└── .gitignore
```

## Requirements

* Python 3.10+
* ChromaDB
* Sentence Transformers

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Usage

From the project directory, run:

```bash
python similarity_search.py
```

The application will:

1. Create a `recipes_collection` ChromaDB collection.
2. Load all `.json` files from `data/`.
3. Add the recipes to the collection.
4. Generate embeddings using `all-MiniLM-L6-v2`.
5. Perform a similarity search for `"pepper"`.
6. Display the three most similar recipes.

Example output:

```text
Collection successfully created: recipes_collection
Collection: 15 documents added to: recipes_collection, source: african_recipes.json
Collection: 15 documents added to: recipes_collection, source: european_recipes.json
Collection: 15 documents added to: recipes_collection, source: asian_recipes.json

Collection contents:
Number of documents: 45

Similar documents to: ['pepper']:
ID:                   african_recipes._8
Document:             Bunny Chow: ...
Source:               african_recipes.json
Distance:             0.7044682502746582
```

## Changing the Search Query

The search query is defined in `similarity_search.py`:

```python
query_term = ["pepper"]
```

Change it to search for another concept:

```python
query_term = ["spicy chicken"]
```

## Embedding Model

The project uses the Sentence Transformers model:

```text
all-MiniLM-L6-v2
```

ChromaDB uses the configured embedding function to automatically generate embeddings when documents are added and when queries are performed.

## License

This project is provided for educational and demonstration purposes.
