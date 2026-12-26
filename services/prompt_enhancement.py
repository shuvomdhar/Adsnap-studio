from typing import Dict, Any, Optional
import requests
import json

def enhance_prompt(
    api_key: str,
    prompt: str,
    **kwargs
) -> str:
    """
    Enhance a prompt using Bria AI's prompt enhancement service.
    
    Args:
        api_key: Bria AI API key
        prompt: Original prompt to enhance
        **kwargs: Additional parameters for the API
    
    Returns:
        Enhanced prompt string
    """
    url = "https://engine.prod.bria-api.com/v1/prompt_enhancer"
    
    headers = {
        'api_token': api_key,
        'Accept': 'application/json',
        'Content-Type': 'application/json'
    }
    
    data = {
        'prompt': prompt,
        **kwargs
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        
        result = response.json()
        if isinstance(result, dict):
            enhanced = (
                result.get("results")
                or result.get("prompt variations")
                or result.get("prompt_variations")
                or result.get("enhanced_prompt")
                or result.get("result")
            )
            if isinstance(enhanced, list):
                enhanced = enhanced[0] if enhanced else None
            if isinstance(enhanced, str) and enhanced.strip():
                return enhanced
        return prompt
    except Exception as e:
        print(f"Error enhancing prompt: {str(e)}")
        return prompt  # Return original prompt on error 