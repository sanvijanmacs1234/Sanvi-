"""Image generation endpoints with quote overlays"""

from fastapi import APIRouter, HTTPException, File, UploadFile
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os
import logging
import requests
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont
import textwrap
from datetime import datetime
import uuid

router = APIRouter()
logger = logging.getLogger(__name__)

class ImageGenerationRequest(BaseModel):
    """Image generation request"""
    prompt: str
    style: str = "realistic"  # realistic, abstract, fantasy, digital art
    size: str = "1024x1024"
    quality: str = "standard"

class ImageWithQuoteRequest(BaseModel):
    """Generate image with quote"""
    prompt: str
    quote: str
    author: str = "VisualMuse"
    style: str = "realistic"

# Quote database
INSPIRATIONAL_QUOTES = [
    {"text": "Creativity takes courage", "author": "Henri Matisse"},
    {"text": "The only limit to imagination is the boundaries of our minds", "author": "Unknown"},
    {"text": "Art is the lie that enables us to realize the truth", "author": "Pablo Picasso"},
    {"text": "Every child is an artist. The problem is how to remain an artist once we grow up", "author": "Pablo Picasso"},
    {"text": "Imagination is more important than knowledge", "author": "Albert Einstein"},
    {"text": "The purpose of art is washing the dust of daily life off our souls", "author": "Pablo Picasso"},
    {"text": "Art washes away from the soul the dust of everyday life", "author": "Pablo Picasso"},
    {"text": "You can't use up creativity. The more you use, the more you have", "author": "Maya Angelou"},
    {"text": "Creativity is intelligence having fun", "author": "Albert Einstein"},
    {"text": "The chief enemy of creativity is good sense", "author": "Pablo Picasso"},
]

@router.post("/generate-image")
async def generate_image(request: ImageGenerationRequest):
    """
    Generate image using Stability AI
    """
    try:
        stability_api_key = os.getenv("STABILITY_API_KEY")
        
        if not stability_api_key:
            raise HTTPException(
                status_code=500,
                detail="Image generation service not configured"
            )
        
        # Enhanced prompt with style
        enhanced_prompt = f"{request.prompt}, {request.style} style, high quality, 4k, professional"
        
        # Call Stability AI API
        response = requests.post(
            "https://api.stability.ai/v1/generation/stable-diffusion-xl-1024-v1-0/text-to-image",
            headers={
                "authorization": f"Bearer {stability_api_key}",
                "Content-Type": "application/json",
            },
            json={
                "text_prompts": [{"text": enhanced_prompt}],
                "cfg_scale": 7,
                "height": 1024,
                "width": 1024,
                "samples": 1,
                "steps": 30,
            },
        )
        
        if response.status_code != 200:
            logger.error(f"Stability AI error: {response.text}")
            raise HTTPException(
                status_code=500,
                detail="Failed to generate image"
            )
        
        data = response.json()
        image_data = data["artifacts"][0]["base64"]
        
        # Save image
        image_id = str(uuid.uuid4())
        image_path = f"generated_images/{image_id}.png"
        
        os.makedirs("generated_images", exist_ok=True)
        
        with open(image_path, "wb") as f:
            f.write(bytes.fromhex(image_data))
        
        return {
            "image_id": image_id,
            "image_url": f"/api/images/{image_id}",
            "message": "Image generated successfully",
            "prompt_used": enhanced_prompt
        }
    
    except Exception as e:
        logger.error(f"Image generation error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Image generation failed: {str(e)}")

@router.post("/generate-image-with-quote")
async def generate_image_with_quote(request: ImageWithQuoteRequest):
    """
    Generate image and overlay with inspirational quote
    """
    try:
        stability_api_key = os.getenv("STABILITY_API_KEY")
        
        if not stability_api_key:
            raise HTTPException(
                status_code=500,
                detail="Image generation service not configured"
            )
        
        # Enhanced prompt
        enhanced_prompt = f"{request.prompt}, {request.style} style, high quality, 4k, professional"
        
        # Generate image
        response = requests.post(
            "https://api.stability.ai/v1/generation/stable-diffusion-xl-1024-v1-0/text-to-image",
            headers={
                "authorization": f"Bearer {stability_api_key}",
                "Content-Type": "application/json",
            },
            json={
                "text_prompts": [{"text": enhanced_prompt}],
                "cfg_scale": 7,
                "height": 1024,
                "width": 1024,
                "samples": 1,
                "steps": 30,
            },
        )
        
        if response.status_code != 200:
            raise HTTPException(status_code=500, detail="Failed to generate image")
        
        # Add quote overlay
        image_data = response.json()["artifacts"][0]["base64"]
        image = Image.open(BytesIO(bytes.fromhex(image_data)))
        
        # Add quote overlay
        image_with_quote = add_quote_overlay(image, request.quote, request.author)
        
        # Save image
        image_id = str(uuid.uuid4())
        image_path = f"generated_images/{image_id}_with_quote.png"
        
        os.makedirs("generated_images", exist_ok=True)
        image_with_quote.save(image_path)
        
        return {
            "image_id": image_id,
            "image_url": f"/api/images/{image_id}/with-quote",
            "quote": request.quote,
            "author": request.author,
            "message": "Image with quote generated successfully"
        }
    
    except Exception as e:
        logger.error(f"Image with quote generation error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Image generation failed: {str(e)}"
        )

@router.post("/random-image-with-quote")
async def random_image_with_quote(request: ImageGenerationRequest):
    """
    Generate image with random inspirational quote
    """
    try:
        import random
        quote_data = random.choice(INSPIRATIONAL_QUOTES)
        
        new_request = ImageWithQuoteRequest(
            prompt=request.prompt,
            quote=quote_data["text"],
            author=quote_data["author"],
            style=request.style
        )
        
        return await generate_image_with_quote(new_request)
    
    except Exception as e:
        logger.error(f"Random image error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to generate image: {str(e)}")

@router.get("/images/{image_id}")
async def get_image(image_id: str):
    """
    Retrieve generated image
    """
    try:
        image_path = f"generated_images/{image_id}.png"
        
        if not os.path.exists(image_path):
            raise HTTPException(status_code=404, detail="Image not found")
        
        return FileResponse(image_path, media_type="image/png")
    
    except Exception as e:
        logger.error(f"Get image error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/images/{image_id}/with-quote")
async def get_image_with_quote(image_id: str):
    """
    Retrieve image with quote overlay
    """
    try:
        image_path = f"generated_images/{image_id}_with_quote.png"
        
        if not os.path.exists(image_path):
            raise HTTPException(status_code=404, detail="Image not found")
        
        return FileResponse(image_path, media_type="image/png")
    
    except Exception as e:
        logger.error(f"Get image error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/quotes/random")
async def get_random_quote():
    """
    Get a random inspirational quote
    """
    import random
    quote = random.choice(INSPIRATIONAL_QUOTES)
    return quote

@router.get("/quotes/all")
async def get_all_quotes():
    """
    Get all available quotes
    """
    return {
        "total": len(INSPIRATIONAL_QUOTES),
        "quotes": INSPIRATIONAL_QUOTES
    }

def add_quote_overlay(image: Image.Image, quote: str, author: str) -> Image.Image:
    """
    Add quote overlay to image with semi-transparent background
    """
    # Create a copy of the image
    img = image.copy()
    
    # Add overlay
    overlay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    
    # Draw semi-transparent background at bottom
    overlay_height = 250
    draw.rectangle(
        [(0, img.height - overlay_height), (img.width, img.height)],
        fill=(0, 0, 0, 180)  # Black with 70% opacity
    )
    
    # Try to use a nice font, fallback to default if not available
    try:
        quote_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
        author_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf", 18)
    except:
        quote_font = ImageFont.load_default()
        author_font = ImageFont.load_default()
    
    # Wrap text
    wrapper = textwrap.TextWrapper(width=60)
    wrapped_quote = "\n".join(wrapper.wrap(text=quote))
    
    # Calculate positions
    quote_y = img.height - overlay_height + 30
    
    # Draw quote
    draw.multiline_text(
        (40, quote_y),
        wrapped_quote,
        font=quote_font,
        fill=(255, 255, 255, 255)  # White text
    )
    
    # Draw author
    author_text = f"— {author}"
    draw.text(
        (40, img.height - 50),
        author_text,
        font=author_font,
        fill=(200, 200, 200, 255)  # Light gray text
    )
    
    # Composite overlay onto image
    img.putalpha(255)
    overlay_rgb = overlay.convert('RGB')
    img.paste(overlay_rgb, (0, 0), overlay)
    
    return img.convert('RGB')
