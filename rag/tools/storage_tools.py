"""
Google Cloud Storage (GCS) Bucket Management Tools for ADK

This module provides tools foor creating and listing GCS buckets
to be used with the Agent Development Kit (ADK).
"""

from google.cloud import storage
from google.api_core.exceptions import GoogleAPIError
from google.adk.tools import ToolContext, FunctionTool
from typing import Dict, Any, Optional
import logging
from rag.config import (
    PROJECT_ID,
    GCS_DEFAULT_STORAGE_CLASS,
    GCS_DEFAULT_LOCATION,
    GCS_LIST_BUCKETS_MAX_RESULTS,
    GCS_LIST_BLOBS_MAX_RESULTS,
    GCS_DEFAULT_CONTENT_TYPE,
    LOG_LEVEL,LOG_FORMAT
)

# Configure logging
logging.basicConfig(
    level=getattr(logging, LOG_LEVEL),
    format=LOG_FORMAT
)

# Initialize the GCS client
client = storage.Client(project=PROJECT_ID)

def create_gcs_bucket(
    tool_context: ToolContext,
    bucket_name: str,
    storage_class: Optional[str] = None,
    location: Optional[str] = None
) -> Dict[str, Any]:
    """
    Creates a new Google Cloud Storage bucket.
    
    Args:
        tool_context: The tool context for ADK
        bucket_name: The name of the bucket to create
        storage_class: Storage class for the bucket (default: STANDARD)
        location: Location for the bucket (default: US for multi-regional)
        
    Returns:
        A dictionary containing the result of the bucket creation
    """
    
    if storage_class is None:
        storage_class = GCS_DEFAULT_STORAGE_CLASS
    if location is None:
        location = GCS_DEFAULT_LOCATION
    try:
        # Initialize the client
        client = storage.Client(project= PROJECT_ID)
    