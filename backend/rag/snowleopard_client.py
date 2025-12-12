"""
SnowLeopard AI Integration
Replaces ChromaDB RAG + GPT-4 pipeline with SnowLeopard's text-to-SQL API
"""
import os
import requests
from typing import Dict, List, Optional
from dotenv import load_dotenv

load_dotenv()


class SnowLeopardClient:
    """Client for interacting with SnowLeopard AI Playground API"""

    def __init__(self, api_key: Optional[str] = None, datafile_id: Optional[str] = None):
        """
        Initialize SnowLeopard client.

        Args:
            api_key: SnowLeopard API key (defaults to env var SNOWLEOPARD_API_KEY)
            datafile_id: SQLite datafile ID from SnowLeopard playground (defaults to env var SNOWLEOPARD_DATAFILE_ID)
        """
        self.api_key = api_key or os.getenv("SNOWLEOPARD_API_KEY")
        self.datafile_id = datafile_id or os.getenv("SNOWLEOPARD_DATAFILE_ID")
        self.base_url = "https://api.snowleopard.ai"

        if not self.api_key:
            raise ValueError(
                "SnowLeopard API key not provided. Set SNOWLEOPARD_API_KEY environment variable."
            )
        if not self.datafile_id:
            raise ValueError(
                "SnowLeopard datafile ID not provided. Set SNOWLEOPARD_DATAFILE_ID environment variable."
            )

    def retrieve(self, user_query: str, context: Optional[str] = None) -> Dict:
        """
        Retrieve data using SnowLeopard's AI-powered text-to-SQL.

        Args:
            user_query: Natural language question
            context: Optional conversation context for follow-up questions

        Returns:
            Dict with 'sql', 'data', and metadata
        """
        url = f"{self.base_url}/datafiles/{self.datafile_id}/retrieve"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        # Enhance query with context if provided
        enhanced_query = user_query
        if context:
            enhanced_query = f"Context: {context}\n\nQuestion: {user_query}"

        payload = {"userQuery": enhanced_query}

        try:
            response = requests.post(url, json=payload, headers=headers, timeout=90)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.Timeout:
            raise Exception(f"SnowLeopard API timeout - the query is taking longer than expected. This might be normal for the first query as SnowLeopard analyzes your schema.")
        except requests.exceptions.RequestException as e:
            raise Exception(f"SnowLeopard API error: {str(e)}")

    def response(self, user_query: str, context: Optional[str] = None) -> Dict:
        """
        Get conversational response with retrieved data (includes natural language summary).

        Args:
            user_query: Natural language question
            context: Optional conversation context

        Returns:
            Dict with 'sql', 'data', 'response' (natural language summary)
        """
        url = f"{self.base_url}/datafiles/{self.datafile_id}/response"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        # Enhance query with context if provided
        enhanced_query = user_query
        if context:
            enhanced_query = f"Context: {context}\n\nQuestion: {user_query}"

        payload = {"userQuery": enhanced_query}

        try:
            response = requests.post(url, json=payload, headers=headers, timeout=90)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.Timeout:
            raise Exception(f"SnowLeopard API timeout - the query is taking longer than expected. This might be normal for the first query as SnowLeopard analyzes your schema.")
        except requests.exceptions.RequestException as e:
            raise Exception(f"SnowLeopard API error: {str(e)}")
