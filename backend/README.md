# AI Chatbot Backend

This backend service powers the AI chatbot using the OpenAI agents SDK and the Gemini-2.5-flash model.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create a `.env` file based on `.env.example` and add your Gemini API key:
```bash
cp .env.example .env
```

3. Run the server:
```bash
python app.py
```

Or using uvicorn directly:
```bash
uvicorn app:app --reload
```

The API will be available at `http://localhost:8000`.

## API Endpoints

- `GET /` - Health check endpoint
- `POST /chat` - Chat endpoint that accepts a JSON payload with a `message` field and returns the AI's response

## Environment Variables

- `GEMINI_API_KEY` - Your Google Gemini API key