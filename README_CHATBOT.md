# AI Native Software Development - With AI Chatbot

This project implements an AI chatbot integrated into the AI Native Software Development book website. The chatbot uses the OpenAI library to interface with Google's Gemini-2.0-flash model.

## Features

- Dedicated chat page at `/chat`
- Floating chat widget available on all pages
- Integration with Google's Gemini model via OpenAI-compatible API
- Real-time chat interface with typing indicators

## Project Structure

```
backend/                    # Python backend for the AI chatbot
├── app.py                 # Main FastAPI application
├── requirements.txt       # Python dependencies
├── .env.example          # Example environment file
└── README.md             # Backend documentation
src/
├── components/
│   └── ChatBot/          # React chatbot components
│       ├── ChatBot.jsx
│       ├── ChatBot.css
│       ├── FloatingChatBot.jsx
│       └── FloatingChatBot.css
├── pages/
│   └── chat/             # Dedicated chat page
│       ├── index.jsx
│       └── chat.css
└── theme/
    └── Root.jsx          # Wrapper to include floating chatbot on all pages
```

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file with your Gemini API key:
```bash
cp .env.example .env
# Then edit .env to add your API key
```

4. Run the backend server:
```bash
python app.py
# Or using uvicorn: uvicorn app:app --reload
```

The backend will run on `http://localhost:8000`

### Frontend Setup

1. Install Node.js dependencies:
```bash
npm install
# or
yarn install
```

2. Run the Docusaurus development server:
```bash
npm start
# or
yarn start
```

The frontend will run on `http://localhost:3000`

## API Endpoints

- `GET /` - Health check
- `POST /chat` - Chat endpoint accepting JSON with `message` field

## Environment Variables

- `GEMINI_API_KEY` - Your Google Gemini API key

## Scripts

The `package.json` includes these additional scripts:
- `npm run backend` - Run the Python backend server
- `npm run backend-dev` - Run the Python backend with auto-reload

## Usage

1. Make sure both backend and frontend servers are running
2. Access the chatbot through:
   - The dedicated page at `/chat`
   - The floating chat widget on any page (bottom right corner)

## Architecture

The chatbot uses:
- FastAPI backend to interface with the Gemini model
- React frontend with a real-time chat interface
- OpenAI library to make requests to the Google Gemini API
- Docusaurus for the documentation website framework