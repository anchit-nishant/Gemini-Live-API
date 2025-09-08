# Gemini Live Chat

A modern, real-time AI conversation application using Google's Gemini Live API with beautiful themes and advanced features.


![Gemini Live Chat Interface](view.png)
*Real-time AI conversation with voice controls and live transcription*

## ✨ Features

- **Real-time Audio Conversation** - Natural voice chat with AI
- **Video Streaming** - Share camera or screen with AI
- **Beautiful Themes** - 6 carefully designed themes (3 dark, 3 light)
- **Voice Activity Detection** - Automatic speech detection
- **Interruption Support** - Cut off AI mid-sentence naturally
- **Live Transcription** - See both your speech and AI responses as text
- **Multiple AI Models** - Choose from different Gemini Live models
- **Voice Selection** - Pick from 5 distinct AI voices
- **Responsive Design** - Works beautifully on desktop and mobile
- **Product Scanner** - Real-time product detection with discount overlays

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Node.js 16+
- Google Cloud Project with Vertex AI enabled
- Gemini Live API access

### Backend Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd GeminiLivevertex
```

2. Create and activate virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install Python dependencies:
```bash
pip install -r backend/requirements.txt
```

4. Set up environment variables:
```bash
# Copy environment template (recommended)
cp .env.example .env

# Edit .env with your settings
nano .env

# Or set manually:
export GOOGLE_CLOUD_PROJECT="your-project-id"
export GOOGLE_CLOUD_LOCATION="us-central1"
```

5. Authenticate with Google Cloud:
```bash
gcloud auth application-default login
```

6. Start the backend server:
```bash
python backend/main.py
```

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend-vue
```

2. Install dependencies:
```bash
npm install
```

3. Set up frontend environment (optional):
```bash
# Copy frontend environment template
cp .env.example .env

# Edit .env to customize API URLs and port (defaults work for local development)
nano .env
```

4. Start the development server:
```bash
npm run dev
```

4. Open your browser to `http://localhost:3000`

## 🎯 Usage

1. **Select AI Model** - Choose your preferred Gemini Live model
2. **Pick a Voice** - Select from 5 unique AI personalities
3. **Choose Theme** - Pick a theme that matches your style
4. **Configure Features** - Toggle voice detection, interruptions, transcription
5. **Connect & Chat** - Click "Connect to AI" and start talking!
6. **Product Scanner** - Switch to scanner mode to detect products and see discount offers

## 🛠️ Tech Stack

**Backend:**
- FastAPI - Modern Python web framework
- google-genai - Official Google AI SDK
- WebSocket - Real-time bidirectional communication
- Vertex AI - Google's machine learning platform

**Frontend:**
- Vue.js 3 - Progressive JavaScript framework
- Nuxt 3 - Vue.js framework with SSR
- Tailwind CSS - Utility-first CSS framework
- WebRTC - Real-time audio/video communication

## 🎵 Audio Features

- **16-bit PCM Audio** - High-quality audio streaming at 16kHz input/24kHz output
- **Voice Activity Detection** - Automatic speech detection with noise gate (0.01 threshold)
- **Real-time Processing** - Low-latency audio transmission (4096-sample chunks)
- **Noise Handling** - Built-in echo cancellation, noise suppression, auto gain control
- **Interruption Support** - Cut off AI mid-sentence naturally

## 📹 Video Features

- **Camera Sharing** - Share your webcam with AI (640×480 resolution)
- **Screen Sharing** - Show your screen to AI (1280×720 resolution)  
- **Frame Rate Control** - Adjustable: 1 FPS, 2 FPS, 5 FPS, or 10 FPS (default: 1 FPS)
- **Format Support** - JPEG compression for efficiency (60% quality, base64 encoded)
- **Manual Capture** - Capture individual frames on demand

## 📱 Product Scanner Features

- **Real-time Detection** - Live product recognition using camera feed
- **Bounding Boxes** - Visual product identification with overlay boxes
- **Discount Overlays** - Display special offers for detected products
- **Mobile Optimized** - Touch-friendly scanner interface for mobile devices
- **Product Database** - Pre-configured offers for iPhone, Fitbit, and more

## 🔧 Configuration

### UI Configuration
The application supports extensive configuration through the UI:
- **Models**: Choose from available Gemini Live models
- **Voices**: Puck, Charon, Kore, Fenrir, Aoede
- **Output Mode**: Audio or text responses
- **Transcription**: Toggle input/output transcription
- **Video**: Enable camera or screen sharing

### Environment Configuration

#### Backend (.env)
```bash
# Google Cloud Settings
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_CLOUD_LOCATION=us-central1

# Model Configuration (pipe-separated: id|name|video|text|description)
GEMINI_MODELS="gemini-live-2.5-flash-preview-native-audio|Gemini Live 2.5 Flash (Native Audio)|true|false|Best for audio-only,gemini-2.0-flash-live-preview-04-09|Gemini 2.0 Flash Live Preview|true|true|Supports all modes,gemini-live-2.5-flash|Gemini Live 2.5 Flash|true|true|Latest 2.5 model"

# Default Models
GEMINI_DEFAULT_MODEL=gemini-live-2.5-flash-preview-native-audio
GEMINI_FALLBACK_TEXT_MODEL=gemini-live-2.5-flash

# Server Configuration
BACKEND_HOST=0.0.0.0
BACKEND_PORT=8000

# Feature Defaults
DEFAULT_ENABLE_VAD=true
DEFAULT_ENABLE_INTERRUPTION=true
DEFAULT_OUTPUT_MODE=audio

# Logging
LOG_LEVEL=INFO
DEBUG_MODE=false
```

#### Frontend (.env)
```bash
# API Configuration
NUXT_PUBLIC_API_BASE_URL=http://localhost:8000
NUXT_PUBLIC_WEBSOCKET_URL=ws://localhost:8000/ws

# Development Settings
PORT=3000
NUXT_PUBLIC_DEBUG_MODE=false
NUXT_PUBLIC_SHOW_MODEL_ENDPOINTS=false
```

### Production Deployment

For production, use environment-specific configurations:

**Production Backend**:
```bash
BACKEND_HOST=0.0.0.0
BACKEND_PORT=8080
LOG_LEVEL=WARNING
DEBUG_MODE=false
```

**Production Frontend**:
```bash
NUXT_PUBLIC_API_BASE_URL=https://your-domain.com
NUXT_PUBLIC_WEBSOCKET_URL=wss://your-domain.com/ws
PORT=3000
```

### Model Auto-Switching

The application automatically switches models when needed:
- **Text Mode + Native Audio Model** → Auto-switches to `GEMINI_FALLBACK_TEXT_MODEL`
- **Video + Text Mode** → Uses latest 2.5 model with video support
- **Audio Mode** → Uses your selected model (no switching)

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.