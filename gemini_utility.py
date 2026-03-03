import os
import json
from PIL import Image
import streamlit as st
import time

import google.generativeai as genai

# working directory path
working_dir = os.path.dirname(os.path.abspath(__file__))

# path of config_data file
config_file_path = f"{working_dir}/config.json"

# Check if config file exists
if not os.path.exists(config_file_path):
    st.error(f"Config file not found at {config_file_path}")
    st.stop()

config_data = json.load(open(config_file_path))

# loading the GOOGLE_API_KEY
GOOGLE_API_KEY = config_data.get("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    st.error("GOOGLE_API_KEY not found in config file")
    st.stop()

# configuring google.generativeai with API key
genai.configure(api_key=GOOGLE_API_KEY)

# Constants for default models
DEFAULT_CHAT_MODEL = "gemini-2.5-flash"
DEFAULT_EMBEDDING_MODEL = "models/embedding-001"  # Using embedding-001 as default


def get_available_models():
    """
    Get all available models that support generateContent
    Returns a list of dictionaries with model info
    """
    try:
        models = genai.list_models()

        # Filter for models that support generateContent
        available_models = [
            {
                'name': m.name,
                'display_name': getattr(m, 'display_name', m.name.replace('models/', '')),
                'simple_name': m.name.replace('models/', ''),
                'methods': m.supported_generation_methods,
                'description': getattr(m, 'description', 'No description available')
            }
            for m in models
            if 'generateContent' in m.supported_generation_methods
        ]

        return available_models

    except Exception as e:
        st.error(f"Error fetching models: {str(e)}")
        return []


def get_embedding_models():
    """
    Get all available models that support embedContent
    Returns a list of dictionaries with model info
    """
    try:
        models = genai.list_models()

        # Filter for models that support embedContent
        embedding_models = [
            {
                'name': m.name,
                'display_name': getattr(m, 'display_name', m.name.replace('models/', '')),
                'simple_name': m.name.replace('models/', ''),
                'methods': m.supported_generation_methods,
                'description': getattr(m, 'description', 'No description available')
            }
            for m in models
            if 'embedContent' in m.supported_generation_methods
        ]

        return embedding_models

    except Exception as e:
        st.error(f"Error fetching embedding models: {str(e)}")
        return []


def initialize_chat_model(model_name):
    """
    Initialize a chat model with the given name
    """
    try:
        # Ensure model_name doesn't have 'models/' prefix twice
        if not model_name.startswith('models/'):
            model_name = f"models/{model_name}"

        model = genai.GenerativeModel(model_name)
        chat_session = model.start_chat(history=[])
        return chat_session

    except Exception as e:
        st.error(f"Error initializing model {model_name}: {str(e)}")
        return None


# get response from Gemini model with image
def gemini_pro_vision_response(prompt, image, model_name=None):
    """
    Get response from vision model
    """
    try:
        if model_name:
            if not model_name.startswith('models/'):
                model_name = f"models/{model_name}"
            model = genai.GenerativeModel(model_name)
        else:
            # Try to find a vision model
            available_models = get_available_models()
            vision_models = [m['name'] for m in available_models
                             if 'vision' in m['name'].lower() or 'pro' in m['name'].lower()]

            if vision_models:
                model = genai.GenerativeModel(vision_models[0])
            else:
                # Fallback to first available model
                if available_models:
                    model = genai.GenerativeModel(available_models[0]['name'])
                else:
                    model = genai.GenerativeModel(DEFAULT_CHAT_MODEL)

        response = model.generate_content([prompt, image])
        return response.text

    except Exception as e:
        return f"Error: {str(e)}"


# SIMPLIFIED: get response from embeddings model - returns full embedding vector
def embeddings_model_response(input_text, model_name=None):
    """
    Get embeddings for input text
    Returns the full embedding vector
    """
    try:
        # Use provided model_name or default to embedding-001
        if model_name:
            # Ensure model name has the correct format for embed_content
            if not model_name.startswith('models/'):
                embedding_model = f"models/{model_name}"
            else:
                embedding_model = model_name
        else:
            embedding_model = DEFAULT_EMBEDDING_MODEL

        # Generate embeddings
        embedding = genai.embed_content(
            model=embedding_model,
            content=input_text,
            task_type="retrieval_document"
        )

        # Return the full embedding list (no truncation)
        embedding_list = embedding["embedding"]
        return embedding_list

    except Exception as e:
        error_msg = str(e)
        return {"error": error_msg}


# get response from text model
def gemini_pro_response(user_prompt, model_name=None):
    """
    Get text response from model
    """
    try:
        if model_name:
            if not model_name.startswith('models/'):
                model_name = f"models/{model_name}"
            model = genai.GenerativeModel(model_name)
        else:
            # Use default model
            model = genai.GenerativeModel(DEFAULT_CHAT_MODEL)

        response = model.generate_content(user_prompt)
        return response.text

    except Exception as e:
        return f"Error: {str(e)}"