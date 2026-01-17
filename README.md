# OpenAI Multimodal Agent

An AI-powered multimodal conversational agent built using OpenAI APIs and Chainlit.  
The application supports real-time interaction through text, image understanding, and audio transcription.

---

## Project Overview

OpenAI Multimodal Agent is an interactive chatbot designed to demonstrate multimodal AI capabilities using large language models. The system intelligently processes different input modalities and generates contextual responses using OpenAI’s multimodal models.

This project is suitable for:
- AI/ML portfolios
- Learning multimodal LLM integration
- Academic demonstrations
- Technical interviews

---

## Features

- Multimodal input support (text, image, audio)
- Image understanding using OpenAI vision models
- Audio transcription using OpenAI Whisper
- Real-time conversational UI using Chainlit
- Secure API key management via environment variables
- Clean and modular project structure

---

## Architecture Overview

User Input (Text / Image / Audio)  
→ Chainlit Interface  
→ Input Processing Layer  
→ OpenAI API (GPT-4o, Whisper)  
→ AI Response  
→ Chainlit UI Output

---

## Tech Stack

- Python 3.10+
- OpenAI API  
  - GPT-4o for multimodal reasoning  
  - Whisper for audio transcription
- Chainlit (conversational UI)
- python-dotenv (environment variable management)
- Base64 encoding for image handling

---

## Project Structure

OpenAI-Multimodal-Agent/  
├── main.py  
├── requirements.txt  
├── .gitignore  
├── .env.example  
├── chainlit.md  
└── README.md  

---

## Setup Instructions

### Clone the Repository

git clone https://github.com/sahilshore/OpenAI-Multimodal-Agent.git  
cd OpenAI-Multimodal-Agent  

---

### Create and Activate Virtual Environment (Windows)

python -m venv genenv  
genenv\Scripts\activate  

---

### Install Dependencies

pip install -r requirements.txt  

---

### Configure Environment Variables

Create a `.env` file in the project root:

OPENAI_API_KEY=your_openai_api_key_here  

Note:
- Do not commit the `.env` file
- OpenAI billing must be enabled to avoid quota errors

---

### Run the Application

python -m chainlit run main.py  

Open your browser and navigate to:

http://localhost:8000  

---

## Usage Guide

### Text Input
Enter a text prompt in the chat interface and receive an AI-generated response.

### Image Input
Upload an image and ask questions related to it. The model analyzes the image and responds contextually.

### Audio Input
Upload an audio file. The audio is transcribed using Whisper and processed by the language model.

---

## Key Implementation Details

### Image Processing
Images are converted to Base64 format and sent to OpenAI using image content blocks.

### Audio Processing
Audio files are transcribed using the Whisper model. The transcribed text is appended to the user query.

### Message Construction
Messages are dynamically created based on the available input modalities, allowing combined multimodal reasoning.

---

## Known Limitations

- Requires OpenAI billing (quota-based usage)
- Audio transcription depends on Whisper availability
- Conversation history is not persisted across sessions

---

## Common Errors and Solutions

### Insufficient Quota (Error 429)

Cause:  
OpenAI billing is not enabled or quota is exhausted.

Solution:  
- Enable billing in the OpenAI dashboard  
- Use a lower-cost model such as `gpt-4o-mini` if needed

---

### Chainlit Launcher Issue on Windows

Always run Chainlit using:

python -m chainlit run main.py  

This avoids Windows launcher path issues.

---

## Future Enhancements

- OpenAI and Groq provider switching
- Conversation memory and context persistence
- Cloud deployment (AWS, Render)
- User authentication and session management
- Usage analytics and logging

---

## Resume Highlight

Developed a multimodal AI agent using OpenAI GPT-4o and Whisper, integrated with Chainlit to support real-time text, image, and audio interactions.

---

## Author

Sahil Shore  
GitHub: https://github.com/sahilshore  

---

## License

This project is licensed under the MIT License.

---

## Acknowledgements

- OpenAI for multimodal APIs  
- Chainlit for the conversational UI framework  
- AI Agents Playlist by Aman for guidance  
