#!/home/facu/python-envs/ollama/bin/python
import subprocess
from utils import get_selected_text, replace_selected_text

def show_notification(message, urgency='low', timeout=2000):
    """Show a notification using notify-send."""
    try:
        subprocess.run(['notify-send', '-u', urgency, '-t', str(timeout), 'Capitalize', message], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error at showing notification: {e}")

def main():
    # Get selected text
    selected_text = get_selected_text()
    if not selected_text:
        show_notification("No text was selected.", urgency='normal', timeout=3000)
        print("No text was selected.")
        return

    # Show start notification
    show_notification("Converting to uppercase...", urgency='low', timeout=2000)

    # Convert text to uppercase using Python
    uppercase_text = selected_text.upper()

    # Replace selected text
    replace_selected_text(uppercase_text)
    show_notification("Conversion to uppercase completed.", urgency='low', timeout=3000)
    print(f"Uppercase text: {uppercase_text}")

if __name__ == "__main__":
    main()