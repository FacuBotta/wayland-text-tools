import subprocess
from time import sleep
import ollama

def get_selected_text():
    """Obtains the selected text from the primary clipboard of Wayland."""
    try:
        result = subprocess.run(['wl-paste', '--primary'], capture_output=True, text=True, check=True)
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"Error at obtaining selected text: {e}")
        return None

def process_text_with_ollama(text, prompt, model='aya-expanse:8b'):
    """Processes the text with Ollama using the provided prompt."""
    try:
        response = ollama.generate(
            model=model,
            prompt=prompt
        )
        return response['response'].strip()
    except Exception as e:
        print(f"Error at processing text with Ollama: {e}")
        return None

def replace_selected_text(text):
    """Copies the text to the clipboard and pastes it to replace the selection."""
    try:
        # Copy the text to the clipboard
        subprocess.run(['wl-copy'], input=text, text=True, check=True)
        # Small delay to ensure the clipboard is ready
        sleep(0.1)
        # Simulate Ctrl+V to paste the text (using wtype or ydotool)
        try:
            subprocess.run(['wtype', text], check=True)
        except FileNotFoundError:
            # Alternative: use ydotool if wtype is not available
            subprocess.run(['ydotool', 'type', text], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error at replacing text: {e}")