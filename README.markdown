# Wayland Text Tools

A set of Python scripts for Arch Linux with Hyprland/Wayland to translate or correct selected text using the Ollama language model. The scripts integrate seamlessly with the Wayland clipboard and provide desktop notifications for a smooth user experience.

- `translate.py`: Translates selected text to English.
- `corrige.py`: Corrects grammar, spelling, and style in the original language of the selected text.

## Features

- Translates text to English or corrects it in its original language using the `aya-expanse:8b` model from Ollama.
- Works with the Wayland clipboard (`wl-paste` and `wl-copy`).
- Simulates text input using `wtype` or `ydotool` to replace selected text.
- Displays desktop notifications during and after processing.
- Lightweight and modular, with shared utilities in `utils.py`.

## Prerequisites

This project is designed for **Arch Linux** (or Arch-based distributions like Omarchy) with **Hyprland** on **Wayland**. The following packages are required:

- **Python 3.10+**: For running the scripts and managing the virtual environment.
- **Ollama**: For text processing with the `aya-expanse:8b` model.
- **wl-clipboard**: For accessing the Wayland clipboard (`wl-paste` and `wl-copy`).
- **libnotify**: For desktop notifications (`notify-send`).
- **wtype** or **ydotool**: For simulating text input to replace the selected text.
- **Hyprland**: The window manager for clipboard and input integration.

## Installation

### 1. Install System Dependencies

Install the required packages using `pacman`:

```bash
sudo pacman -S python wl-clipboard libnotify wtype
```

### 2. Install and Configure Ollama

1. Install Ollama following the [official instructions](https://ollama.com/download):
   ```bash
   curl -fsSL https://ollama.com/install.sh | sh
   ```
2. Pull the `aya-expanse:8b` model:
   ```bash
   ollama pull aya-expanse:8b
   ```
3. Start the Ollama server manually to test:
   ```bash
   ollama serve &
   ```

### 3. Set Up the Python Virtual Environment

Create a virtual environment to manage Python dependencies:

```bash
python -m venv ~/python-envs/ollama
source ~/python-envs/ollama/bin/activate
pip install ollama
```

> **Note**: The scripts use a Python virtual environment located at `~/python-envs/ollama`. If your virtual environment is in a different path, update the shebang line (the first line, e.g., `#!/home/your_username/python-envs/ollama/bin/python`) in `translate.py` and `corrige.py` to match your setup.

### 4. Clone the Repository

Clone this repository to your preferred directory (e.g., `~/scripts`):

```bash
git clone https://github.com/FacuBotta/wayland-text-tools.git ~/scripts/wayland-text-tools
cd ~/scripts/wayland-text-tools
```

### 5. Make Scripts Executable

Grant execution permissions to the scripts:

```bash
chmod +x translate.py corrige.py
```

## Usage

1. **Start Ollama**: Ensure the Ollama server is running:

   ```bash
   ollama serve &
   ```

   See the "Autostart Ollama with Hyprland" section for automatic startup.

2. **Select Text**: Highlight text in any application (e.g., a text editor or browser).

3. **Run a Script**:

   - To translate to English:
     ```bash
     ./translate.py
     ```
   - To correct grammar, spelling, and style:
     ```bash
     ./corrige.py
     ```

   The selected text will be replaced with the translated or corrected version, and notifications will indicate the progress ("Translating...Correcting...") and completion ("Completed translation Correction completed").

## Autostart Ollama with Hyprland

To ensure Ollama starts automatically with your Hyprland session:

1. Edit `~/.config/hypr/autostart.conf` (create it if it doesn't exist):
   ```bash
   mkdir -p ~/.config/hypr
   nano ~/.config/hypr/autostart.conf
   ```
2. Add the following line:
   ```bash
   exec-once = pgrep -x ollama || /usr/bin/ollama serve &
   ```
3. Save and restart Hyprland

> **Note**: This ensures Ollama only starts if it's not already running.

## Configure Keyboard Shortcuts

For convenience, bind the scripts to keyboard shortcuts in `~/.config/hypr/hyprland.conf`:

```bash
bind = SUPER SHIFT, T, exec, /home/$USER/scripts/wayland-text-tools/translate.py
bind = SUPER SHIFT, C, exec, /home/$USER/scripts/wayland-text-tools/corrige.py
```

Replace `/home/$USER/scripts/wayland-text-tools` with the actual path to the scripts.

## Troubleshooting

- **Model issues**: If `aya-expanse:8b` produces unexpected output (e.g., explanations), try a different model like `llama3`:
  ```bash
  ollama pull llama3
  ```
  Update `utils.py` to use the new model:
  ```python
  def process_text_with_ollama(text, prompt, model='llama3'):
  ```

## Contributing

Feel free to open issues or submit pull requests to improve the scripts. Suggestions for new features, such as support for other languages or models, are welcome!

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE.txt) file for details.
