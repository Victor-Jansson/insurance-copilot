# Insurance Co-pilot Chatbot

This is a demo application showcasing Nova Sonic capabilities using a Next.js frontend with a FastAPI backend. The project demonstrates modular tool integration, real-time audio features, and dynamic UI rendering in a dynamic interface.

## 🚗 Roadside Assistance AI Agent

The latest addition to this project is a comprehensive Roadside Assistance AI Agent designed for a leading car insurance company. This agent automates the entire workflow from initial client contact to service dispatch, increasing efficiency and accuracy compared to the traditional human-operated process.

### Key Features

- **Voice-Based Client Interaction**: Clients can speak directly to the AI agent to report incidents
- **Automated Data Collection**: Gathers all relevant client information
- **Policy Coverage Validation**: Checks if the reported incident is covered by the client's policy
- **Intelligent Service Dispatch**: Finds the nearest appropriate service provider
- **Client Updates**: Sends notifications to keep the client informed

See [DEMO_GUIDE.md](DEMO_GUIDE.md) for detailed information about the roadside assistance agent and [TEST_SCENARIO.md](TEST_SCENARIO.md) for sample test cases.

## 🚀 Demo Features

- **Modular Tool System**: Demonstrates extensible tool architecture
- **Real-time Audio**: Audio capture and playback capabilities
- **UI Components**: Supports dynamic rendering of tool outputs (text, cards, images, videos, PDFs)
- **Frontend**: Built with Next.js, TypeScript, and Tailwind CSS
- **Async Backend**: FastAPI-powered backend with async tool execution
- **Barge-in Support**: For natural voice interactions

## 🖥️ Interface

The interface features two main control buttons:

- **Power Button**: Establishes WebSocket connection with the backend
- **Mic Button**: Starts/stops the Nova Sonic session for voice interaction

**Usage Flow:**

1. Click **Power** to connect to backend
2. Click **Mic** to begin voice conversation with Nova Sonic
3. Speak naturally - tool outputs appear in the display canvas

## 📁 Project Structure

```
sample-nova-sonic-agentic-chatbot
├── backend/                 # Python FastAPI backend
│   ├── api/                # API endpoints and apps
│   ├── tools/              # Modular tool system
│   │   ├── base/           # Base classes and registry
│   │   ├── categories/     # Tool categories
│   │   │   ├── utility/    # Utility tools
│   │   │   ├── media/      # Media processing tools
│   │   │   └── order/      # Order management tools
│   │   └── tool_manager.py # Tool registration and management
│   ├── main.py             # FastAPI application entry point
│   └── requirements.txt    # Python dependencies
├── frontend/               # Next.js frontend
│   ├── app/               # Next.js app directory
│   ├── components/        # React components
│   │   ├── ui/           # Base UI components
│   │   ├── tool-outputs/ # Tool result components
│   │   └── apps/         # Application components
│   ├── lib/              # Utility functions
│   ├── public/           # Static assets
│   └── package.json      # Node.js dependencies
└── README.md             # Project documentation
```

## 🛠️ Setup and Installation

### Prerequisites

- **Python 3.8+**
- **Node.js 18+**
- **npm or yarn**

### Backend Setup

1. **Navigate to backend directory:**

   ```bash
   cd backend
   ```

2. **Create virtual environment:**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the backend server:**
   ```bash
   python main.py
   ```

### Debug Audio Configuration

The application includes an optional debug audio recording feature for development and troubleshooting purposes.

**Default Behavior:** Audio recording is **disabled** by default.

**To enable debug audio recording:**

```bash
export SAVE_DEBUG_AUDIO=true
python main.py
```

**To explicitly disable debug audio recording:**

```bash
export SAVE_DEBUG_AUDIO=false
python main.py
```

**Audio files are saved to:**

- **Input audio:** `backend/debug_audio/input_YYYYMMDD_HHMMSS.wav` (16kHz, 16-bit)
- **Output audio:** `backend/debug_audio/output_YYYYMMDD_HHMMSS.wav` (24kHz, 16-bit)

**Note:** Debug audio files are created per session and automatically timestamped. This feature is useful for debugging audio quality issues or analyzing conversation flows.

### Frontend Setup

1. **Navigate to frontend directory:**

   ```bash
   cd frontend
   ```

2. **Install dependencies:**

   ```bash
   npm install
   ```

3. **Run the development server:**

   ```bash
   npm run dev
   ```

4. **Access the application:**
   Open [http://localhost:3000](http://localhost:3000) in your browser

## 🏗️ Architecture

### Backend Architecture

- **FastAPI Framework**: High-performance async web framework
- **Tool Registry**: Dynamic tool discovery and registration system
- **Category-based Organization**: Tools organized by functionality (utility, media, order, vehicle)
- **Async Execution**: Non-blocking tool execution with proper error handling
- **Workflow-based Design**: Tools designed to work together in a complete workflow

### Frontend Architecture

- **Next.js 14**: React framework with App Router
- **TypeScript**: Type-safe development
- **Tailwind CSS**: Utility-first CSS framework
- **Component-based**: Modular UI components for tool outputs
- **Real-time Features**: Audio capture and playback capabilities

### Tool System

The tool system demonstrates a modular architecture where each tool:

- Inherits from `BaseTool` base class
- Defines its own configuration schema
- Implements async execution logic
- Returns **dual results**: `model_result` and `ui_result`

**Dual Result Architecture:**

- **`model_result`**: Sent back to Nova Sonic for context and conversation flow
- **`ui_result`**: Sent to frontend with `type` field determining how content is displayed (cards, images, text, etc.)

## 🔧 Demo Tools

- **DispatchTowTruckTool**: Dispatch a tow truck to a specified location
- **ValidateCoverageTool**: Validate if an accident is covered by the insurance policy
- **GarageFinderTool**: Find the closest garage or repair facility
- **ClientInfoTool**: Store and retrieve client information
- **NotificationTool**: Send notifications to clients about their service status

## 🎨 UI Components

The system has some pre-built UI component types that can bee hooked up to tool responses (via ui_result):

- **Text**: Simple text output
- **Card**: Rich card with title, description, and details
- **Image**: Image display with metadata
- **Video**: Embedded video content
- **PDF**: PDF document viewer
