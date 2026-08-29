# Similarity Search with ChromaDB

A small Python project demonstrating **semantic similarity search** using [ChromaDB](https://www.trychroma.com/) and a Sentence Transformers embedding model.

The project loads recipe data from JSON files, stores the documents in a ChromaDB collection, automatically generates embeddings, and searches for recipes that are semantically similar to user-defined queries.

## Features

* Load recipes from JSON files
* Automatically discover `.json` files in the `data/` directory
* Generate embeddings with the `all-MiniLM-L6-v2` Sentence Transformers model
* Store recipe documents and embeddings in ChromaDB
* Use cosine distance for similarity search
* Run multiple search queries in a single execution
* Display matching documents, source files, and similarity distances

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
├── .gitignore
└── README.md
```

## Requirements

* Python 3.10+
* ChromaDB
* Sentence Transformers
* Dependencies listed in `requirements.txt`

Install the project dependencies:

```bash
pip install -r requirements.txt
```

Using a virtual environment is recommended:

```bash
python -m venv .venv
```

Activate it on macOS/Linux:

```bash
source .venv/bin/activate
```

Or on Windows:

```powershell
.venv\Scripts\activate
```

Then install the dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application from the project directory:

```bash
python similarity_search.py
```

The application will:

1. Create a `recipes_collection` ChromaDB collection.
2. Discover all `.json` files in the `data/` directory.
3. Load the recipe data from each file.
4. Add the recipes to the collection with source metadata.
5. Generate embeddings using `all-MiniLM-L6-v2`.
6. Perform semantic similarity searches for:

   * `pepper`
   * `ginger`
   * `peanuts`
7. Display the three most similar recipes for each query.

The ChromaDB client is created in memory, so the collection is rebuilt each time the application runs.

## Example Output

The exact results and distances can vary depending on the installed library versions and embedding model, but the output follows this general format:

```text
Collection successfully created: recipes_collection
Collection: 15 documents added to: recipes_collection, source: african_recipes.json
Collection: 15 documents added to: recipes_collection, source: european_recipes.json
Collection: 15 documents added to: recipes_collection, source: asian_recipes.json

Collection contents:
Number of documents: 45

Similar documents to: pepper:
ID:                   african_recipes_8
Document:             Bunny Chow: ...
Source:               african_recipes.json
Distance:             0.704...

Similar documents to: ginger:
ID:                   ...
Document:             ...
Source:               ...
Distance:             ...

Similar documents to: peanuts:
ID:                   ...
Document:             ...
Source:               ...
Distance:             ...
```

## Changing the Search Queries

The search queries are defined in `similarity_search.py`:

```python
query_term = ["pepper", "ginger", "peanuts"]
```

You can replace these terms with other words or phrases. For example:

```python
query_term = ["spicy chicken", "vegetarian", "rice dishes"]
```

Each query returns the three most semantically similar recipes.

## How It Works

### 1. Loading the Data

`load_data.py` contains the `load_data()` function, which reads a JSON file and converts its recipe entries into a list of text documents.

### 2. Creating the ChromaDB Collection

`similarity_search.py` creates a ChromaDB collection named:

```text
recipes_collection
```

The collection is configured to use **cosine distance** for similarity comparisons.

### 3. Generating Embeddings

The project uses the Sentence Transformers model:

```text
all-MiniLM-L6-v2
```

ChromaDB uses the configured embedding function to generate vector embeddings for the recipe documents and query text.

### 4. Performing Similarity Search

The application uses ChromaDB's `query()` method to find the three closest documents for each search term:

```python
results = collection.query(
    query_texts=query,
    n_results=3,
)
```

The returned results include document IDs, recipe text, source metadata, and distances.

## Data

The sample dataset contains recipes organized into three JSON files:

* `african_recipes.json`
* `asian_recipes.json`
* `european_recipes.json`

The application automatically processes every `.json` file found in the `data/` directory, so additional recipe files can be added without modifying the loading loop.

## Notes

* The ChromaDB database is currently **in-memory** and is not persisted to disk.
* The Sentence Transformers model may be downloaded the first time it is used.
* Similarity results depend on the embedding model and the contents of the recipe dataset.
* Lower cosine distance indicates greater similarity.

## License

This project is provided for educational and demonstration purposes.
