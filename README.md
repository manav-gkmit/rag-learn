# RAG Implementation

To run the project for yourself ensure a running PostgreSQL server with pgvector installed, then follow these steps:

```sh
git clone https://github.com/manav-gkmit/rag-learn
cd rag-learn
```

```sh
python3 -m src.llmcore.ingestion.ingestion
python3 -m src.main
```