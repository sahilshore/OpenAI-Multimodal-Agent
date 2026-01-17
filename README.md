# OpenAI Multimodal Agent

OpenAI Multimodal Agent is an AI-powered conversational application built using OpenAI APIs and Chainlit.  
The system supports multiple input modalities including text, images, and audio, and generates intelligent, context-aware responses in real time.

---

## Project Information

This project demonstrates the implementation of a multimodal AI agent by integrating large language models with a conversational interface. The application dynamically processes user inputs and routes them to appropriate OpenAI models for reasoning and response generation.

The agent supports:
- Text-based conversational interaction using OpenAI language models
- Image understanding and visual reasoning using OpenAI vision-capable models
- Audio transcription using OpenAI Whisper

---

## Models and APIs Used

The following OpenAI models and APIs are used in this project:

- **GPT-4o** – for multimodal reasoning across text and image inputs  
- **Whisper (whisper-1)** – for audio transcription (speech-to-text)  
- **OpenAI Chat Completions API** – for generating conversational responses  

---

## Use Cases

The OpenAI Multimodal Agent can be applied in multiple scenarios, such as:

- AI-powered chat assistant for general question answering  
- Visual question answering and image analysis  
- Speech-to-text based interaction systems  
- Educational assistant for explaining images, diagrams, or spoken content  
- Prototype for multimodal customer support systems  
- Research and experimentation with multimodal large language models  

---

## How to Use

### 1. Clone the Repository

git clone https://github.com/sahilshore/OpenAI-Multimodal-Agent.git  
cd OpenAI-Multimodal-Agent  

---

### 2. Create and Activate Virtual Environment (Windows)

python -m venv genenv  
genenv\Scripts\activate  

---

### 3. Install Dependencies

pip install -r requirements.txt  

---

### 4. Configure API Key

Create a `.env` file in the project root directory and add:

OPENAI_API_KEY=your_openai_api_key_here  

Ensure that OpenAI billing is enabled for your account to avoid quota-related errors.

---

### 5. Run the Application

python -m chainlit run main.py  

Open a browser and navigate to:

http://localhost:8000  (as you have recieved)

---

### 6. Interact with the Agent

- Enter text prompts to start a conversation  
- Upload images to ask questions related to visual content  
- Upload audio files to transcribe speech and receive AI-generated responses  

---

This completes the setup and usage of the OpenAI Multimodal Agent.
