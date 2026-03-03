# 🧠 Gemini AI Multi-Feature Web App

A powerful AI-based web application built using **Streamlit** and **Google Gemini API**.
This project integrates chatbot functionality, image captioning, text embeddings, and general Q&A into a single modular AI system.

---

# 🚀 Project Overview

This application provides four major AI-powered features:

1. 🤖 ChatBot (Text-to-Text using Gemini-Pro)
2. 📷 Image Captioning (Image + Text using Gemini-Pro-Vision)
3. 🔡 Text Embeddings (Text-to-Vector conversion)
4. ❓ Ask Me Anything (Direct AI Question Answering)

The project follows **modular programming architecture**, separating frontend (Streamlit UI) and backend AI logic.

---

# 🏗️ Project Architecture

User → Streamlit UI → gemini_utility.py → Google Gemini API → Response → UI Display

---

# 🧩 Technologies Used

* Python
* Streamlit
* Google Generative AI (Gemini API)
* PIL (Python Imaging Library)
* JSON (for configuration management)

---

# 📂 Project Structure

```
project-root/
│
├── main.py                  # Main Streamlit application (Frontend)
├── gemini_utility.py       # Backend logic for Gemini API
├── config.json             # Stores API Key securely
├── demo_video.mp4          # Project demo video (placed in root)
└── README.md               # Project documentation
```

---

# 🔐 API Key Management

The Google API key is stored inside `config.json` to ensure:

* Security (Avoid hardcoding secrets)
* Clean code structure
* Easy configuration management

Example:

```json
{
  "GOOGLE_API_KEY": "your_api_key_here"
}
```

---

# 🤖 Feature 1: ChatBot

* Uses `gemini-pro` model
* Maintains conversation history using Streamlit session state
* Provides contextual AI responses

### Key Concept Used:

* Session State Management
* Text-to-Text AI Model

---

# 📷 Feature 2: Image Captioning

* Uses `gemini-pro-vision`
* Accepts image + prompt
* Generates intelligent captions

### Key Concept Used:

* Multimodal AI (Image + Text)
* Image preprocessing with PIL

---

# 🔡 Feature 3: Text Embeddings

* Converts text into numerical vector representation
* Uses `models/embedding-001`

### Use Cases:

* Semantic search
* Similarity comparison
* AI retrieval systems

---

# ❓ Feature 4: Ask Me Anything

* Simple text-to-text AI interaction
* Direct response from Gemini-Pro model

---

# 🧠 Important Concepts Implemented

* Embeddings (Vector Representation of Text)
* Modular Programming
* API Integration
* Secure Configuration Handling
* Stateful Chat Sessions
* Multimodal AI Processing

---

# 📌 Future Improvements

* Add persistent database memory
* Deploy on Streamlit Cloud or Render
* Implement user authentication
* Add RAG-based document chatbot

---

# 👩‍💻 Author

Ayesha Usman
Computer Science Student | AI & Web Development Enthusiast

---

# ⭐ Final Note

This project demonstrates practical implementation of modern Generative AI systems using Google's Gemini models, showcasing both text-based and vision-based AI capabilities in a production-style modular structure.
