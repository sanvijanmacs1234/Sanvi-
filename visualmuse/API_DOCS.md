# VisualMuse API Documentation

## Base URL
```
http://localhost:8000/api
```

## Endpoints

### Health Check
#### GET /health
```bash
curl http://localhost:8000/api/health
```
**Response:**
```json
{
  "status": "healthy",
  "service": "VisualMuse API",
  "version": "1.0.0"
}
```

### Chat
#### POST /chat
Send a message and receive an AI response
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Generate a beautiful sunset",
    "conversation_history": []
  }'
```

**Response:**
```json
{
  "response": "Beautiful sunset description...",
  "image_prompt": "Detailed image prompt...",
  "should_generate_image": true,
  "tokens_used": 156
}
```

#### GET /chat/suggestions
Get conversation starters
```bash
curl http://localhost:8000/api/chat/suggestions
```

### Image Generation
#### POST /generate-image
Generate image from prompt
```bash
curl -X POST http://localhost:8000/api/generate-image \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "A serene mountain landscape",
    "style": "realistic"
  }'
```

#### POST /random-image-with-quote
Generate image with random inspirational quote
```bash
curl -X POST http://localhost:8000/api/random-image-with-quote \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "A mystical forest",
    "style": "fantasy"
  }'
```

**Response:**
```json
{
  "image_id": "uuid-here",
  "image_url": "/api/images/uuid-here/with-quote",
  "quote": "Creativity takes courage",
  "author": "Henri Matisse",
  "message": "Image with quote generated successfully"
}
```

#### GET /images/{image_id}
Retrieve generated image
```bash
curl http://localhost:8000/api/images/{image_id}
```

#### GET /quotes/random
Get random inspirational quote
```bash
curl http://localhost:8000/api/quotes/random
```

#### GET /quotes/all
Get all available quotes
```bash
curl http://localhost:8000/api/quotes/all
```
