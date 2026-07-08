"""Chat endpoints for VisualMuse"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import os
import logging
import openai

router = APIRouter()
logger = logging.getLogger(__name__)

# Initialize OpenAI
openai.api_key = os.getenv("OPENAI_API_KEY")

class Message(BaseModel):
    """Message model"""
    role: str  # "user" or "assistant"
    content: str

class ChatRequest(BaseModel):
    """Chat request model"""
    message: str
    conversation_history: Optional[List[Message]] = None
    user_id: Optional[str] = None

class ChatResponse(BaseModel):
    """Chat response model"""
    response: str
    image_prompt: Optional[str] = None
    should_generate_image: bool
    tokens_used: int

# System prompt for VisualMuse
SYSTEM_PROMPT = """You are VisualMuse, a creative and friendly AI chatbot with the ability to generate beautiful images and inspirational quotes. 

Your personality:
- Creative and imaginative
- Supportive and encouraging
- Knowledgeable about art, design, and creativity
- Professional yet warm in tone

When a user asks for image generation, you should:
1. Create a detailed, vivid image description
2. Output: "IMAGE_PROMPT_START: [your detailed prompt] :IMAGE_PROMPT_END"
3. Continue with your response including an inspirational quote

Always try to include relevant inspirational quotes in your responses.
You can detect image generation requests by keywords like: "create", "generate", "draw", "design", "image", "picture", "visualize", etc."""

@router.post("/chat")
async def chat(request: ChatRequest):
    """
    Main chat endpoint
    Process user message and generate AI response
    """
    try:
        # Build conversation history
        messages = []
        
        if request.conversation_history:
            messages.extend([
                {"role": msg.role, "content": msg.content} 
                for msg in request.conversation_history
            ])
        
        # Add current message
        messages.append({
            "role": "user",
            "content": request.message
        })
        
        # Call OpenAI API
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                *messages
            ],
            temperature=0.8,
            max_tokens=500
        )
        
        # Extract response
        ai_response = response.choices[0].message.content
        tokens_used = response.usage.total_tokens
        
        # Check if response contains image prompt
        image_prompt = None
        should_generate_image = False
        
        if "IMAGE_PROMPT_START:" in ai_response and ":IMAGE_PROMPT_END" in ai_response:
            should_generate_image = True
            start_idx = ai_response.find("IMAGE_PROMPT_START:") + len("IMAGE_PROMPT_START:")
            end_idx = ai_response.find(":IMAGE_PROMPT_END")
            image_prompt = ai_response[start_idx:end_idx].strip()
            
            # Clean response (remove image prompt markers)
            ai_response = ai_response.replace(f"IMAGE_PROMPT_START: {image_prompt} :IMAGE_PROMPT_END", "").strip()
        
        return ChatResponse(
            response=ai_response,
            image_prompt=image_prompt,
            should_generate_image=should_generate_image,
            tokens_used=tokens_used
        )
    
    except Exception as e:
        logger.error(f"Chat error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Chat processing error: {str(e)}")

@router.get("/chat/suggestions")
async def get_suggestions():
    """
    Get conversation starters and suggestions
    """
    suggestions = [
        "Generate an image of a serene mountain landscape at sunrise",
        "Create a futuristic city with neon lights",
        "Design a fantasy forest with magical creatures",
        "Draw a peaceful meditation space with inspiring quotes",
        "Visualize a dreamy underwater world",
        "Create an abstract art piece about growth and transformation"
    ]
    
    return {
        "suggestions": suggestions,
        "message": "Try one of these prompts to get started!"
    }
