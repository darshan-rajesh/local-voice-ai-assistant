# 🧠 Local Voice AI Assistant

A privacy-focused, offline voice-controlled AI assistant built using Python and open-source AI models.

## 🚀 Features
- Voice commands
- Spoken responses
- Real-time weather updates
- Latest news briefing
- PC performance monitoring
- AI responses using a local LLM (Mistral 7B)

## 🛠 Tech Stack
Python • Whisper • Mistral 7B • llama.cpp • Tkinter • psutil • FFmpeg

## 🔒 Privacy First
This assistant:
- Cannot access personal files
- Cannot execute system commands
- Does not send data to external AI servers

## ⚙️ Setup

1. Clone the repo
2. Install dependencies:
   pip install -r requirements.txt
3. Install FFmpeg and add to PATH
4. Download a GGUF Mistral model and place in /models
5. Create a `.env` file for API keys (not included)
6. Run:
   python gui.py
