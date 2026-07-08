# ✨ VisualMuse - AI Chatbot with Image Generation

An intelligent AI chatbot that generates beautiful, creative images paired with inspirational quotes based on user prompts.

## Features

- 🤖 **Intelligent Conversational AI** - Natural language processing with context awareness
- 🎨 **Image Generation** - Creates stunning images from text prompts
- 💬 **Dynamic Quotes** - Adds relevant inspirational quotes to generated images
- 🎯 **Creative & Attractive** - Modern UI with smooth interactions
- 🌈 **Customizable Themes** - Multiple color schemes and styles

## Tech Stack

- **Backend**: Python (FastAPI)
- **AI Models**: OpenAI GPT-4, Stability AI
- **Frontend**: React.js with TypeScript
- **Image Processing**: Pillow
- **Database**: PostgreSQL
- **Containerization**: Docker

## Quick Start with Docker

```bash
# Navigate to project
cd visualmuse

# Create .env file
cp .env.example .env

# Add your API keys to .env
# OPENAI_API_KEY=sk-...
# STABILITY_API_KEY=sk-...

# Start everything
docker-compose up --build

# Open browser
http://localhost:3000
```

## Manual Installation

### Backend Setup

```bash
cd visualmuse
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys
python app.py
```

### Frontend Setup (in another terminal)

```bash
cd visualmuse/frontend
npm install
npm start
```

## API Endpoints

### Chat
- `POST /api/chat` - Send message and get AI response
- `GET /api/chat/suggestions` - Get conversation starters

### Image Generation
- `POST /api/generate-image` - Generate image from prompt
- `POST /api/generate-image-with-quote` - Image with quote overlay
- `POST /api/random-image-with-quote` - Image with random inspirational quote
- `GET /api/images/{id}` - Retrieve generated image

### Quotes
- `GET /api/quotes/random` - Get random inspirational quote
- `GET /api/quotes/all` - Get all available quotes

## Usage Examples

```bash
# Send a chat message
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Create a beautiful sunset over mountains",
    "conversation_history": []
  }'

# Generate random image with quote
curl -X POST http://localhost:8000/api/random-image-with-quote \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "A mystical forest with magical lights",
    "style": "fantasy"
  }'
```

## Configuration

Edit `.env` file:

```env
OPENAI_API_KEY=sk-your-key-here
STABILITY_API_KEY=sk-your-key-here
DEBUG=True
CORS_ORIGINS=["http://localhost:3000"]
IMAGE_SIZE=1024x1024
```

## Project Structure

```
visulmuse/
├── routers/
│   ├── __init__.py
│   ├── health.py
│   ├── chat.py
│   └── image_generation.py
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
├── app.py
├── requirements.txt
├── .env.example
├── docker-compose.yml
├── Dockerfile.backend
└── API_DOCS.md
```

## License

MIT License
