"""
RAG Corpus Management Tools for Vertex AI using ADK function tool pattern.

RAG Corpus Management:
1. Create a new RAG corpus 
2. Update an existing RAG corpus 
3. List all RAG corpus
4. Get details of a specific RAG corpus
5. Delete a RAG Corpus 

RAG File Management (within a corpus):
6. Upload RAG files
7. List RAG files
8. Get RAG file details
9. Delete RAG files
10. Query RAG files
"""

import vertexai 
from vertexai.preview import rag 
from google.adk.tools import FunctionTool
from typing import Dict, Optional, Any 
from rag.config import(
    PROJECT_ID,
    LOCATION,
    RAG_DEFAULT_EMBEDDING_MODEL,
    RAG_DEFAULT_TOP_K,
    RAG_DEFAULT_SEARCH_TOP_K,
    RAG_DEFAULT_VECTOR_DISTANCE_THRESHOLD,
    RAG_DEFAULT_PAGE_SIZE
)

# Initialize Vertex AI API 
vertexai.init(project=PROJECT_ID, location=LOCATION)

def create_rag_corpus(
    display_name:str,
    description: Optional[str] = None,
    embedding_model: Optional[str] = None
) -> Dict[str,Any]:
    """Creates a new RAG Corpus in Vertex AI .
    
    Args:
        display_name: A human-readable name for the corpus 
        description: Optional description for the corpus 
        embedding_model: The embedding model to use (default: text-embedding-004)
    
    Returns:
        A dictionary containing the created corpus details includng:
        - status: "success" or "error" 
        - corpus_name: The full resource name of the created corpus 
        - corpus_id : The ID portion of the corpus name 
        - display_name : The human-readable name provided 
        - error_message : Present only if an error occured 
    """
    if embedding_model is None:
        embedding_model = RAG_DEFAULT_EMBEDDING_MODEL
    try:
        # Configure embedding model 
        embedding_model_config = rag.EmbeddingModelConfig(
            publisher_model = f"publishers/google/models/{embedding_model}"
        )    
        
        # Create the corpus 
        corpus = rag.create_corpus(
            display_name=display_name,
            description= description or f"RAG corpus: {display_name}",
            embedding_model_config=embedding_model_config,
        )    
        
        # Extract corpus ID from the full name 
        corpus_id = corpus.name.split('/')[-1]
        
        return {
            "status": "success",
            "corpus_name": corpus.name,
            "corpus_id": corpus_id,
            "display_name": corpus.display_name,
            "message": f"Successfully created RAG corpus '{display_name}'"
        }
    except Exception as e: 
        return {
            "status": "error",
            "error_message": str(e),
            "message": f"Failed to create RAG corpus '{display_name}' : {str(e)}"
        }
    
