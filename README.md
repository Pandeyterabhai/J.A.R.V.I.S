# J.A.R.V.I.S
Python Based Voice Assistance.
# J.A.R.V.I.S. – Python Voice Assistant 🎙️

A Python-based voice-controlled desktop assistant that listens for voice commands, recognises speech, and performs simple tasks such as opening websites and playing music.

## 🚀 Features

- **Wake Word Detection:** Activates when the user says "Jarvis".
- **Voice Recognition:** Captures and processes spoken commands using SpeechRecognition.
- **Text-to-Speech:** Provides spoken responses through Windows Speech API.
- **Website Navigation:** Opens frequently used websites through voice commands.
- **Music Playback:** Plays selected songs using YouTube links stored in a separate Python module.
- **Command Handling:** Responds to unsupported commands with a voice message.

## 🛠️ Technologies & Libraries

- Python
- SpeechRecognition
- PyAudio
- Webbrowser
- Subprocess
- Windows PowerShell Speech API

## 📂 Project Structure

```text
JARVIS/
│
├── main.py
├── musicLibrary.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/JARVIS.git
```

### 2. Navigate to the project directory

```bash
cd JARVIS
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the assistant

```bash
python main.py
```

Make sure your microphone is connected and working.

## 🎯 Available Voice Commands

First say **"Jarvis"** to activate the assistant, then give one of the following commands.

| Voice Command  | Action                   |
| -------------- | ------------------------ |
| Open YouTube   | Opens YouTube            |
| Open Google    | Opens Google             |
| Open Facebook  | Opens Facebook           |
| Open Instagram | Opens Instagram          |
| Open Twitter   | Opens Twitter            |
| Open Gmail     | Opens Gmail              |
| Open LinkedIn  | Opens LinkedIn           |
| Open PW        | Opens Physics Wallah     |
| Play Luxury    | Plays Luxury on YouTube  |
| Play Ghost     | Plays Ghost on YouTube   |
| Play Pull Up   | Plays Pull Up on YouTube |

More commands and songs can be added by modifying the command handler and `musicLibrary.py`.

## 🎵 Adding More Songs

To add songs, update the `music` dictionary inside `musicLibrary.py`:

```python
music = {
    "luxury": "YOUTUBE_URL",
    "ghost": "YOUTUBE_URL",
    "pull up": "YOUTUBE_URL",
    "new song": "NEW_YOUTUBE_URL"
}
```

Use lowercase song names to ensure they match the normalised voice commands.

## ⚠️ Requirements & Limitations

- Designed primarily for Windows.
- Requires an active internet connection for Google's online speech recognition service and opening web links.
- Requires a working microphone.
- Text-to-speech uses Windows PowerShell and the System.Speech assembly.
- Voice recognition accuracy may vary depending on background noise and pronunciation.
- Currently supports a predefined set of commands rather than unrestricted conversational interaction.

## 🔮 Future Improvements

- Add more voice commands and desktop automation features.
- Improve speech recognition and error handling.
- Implement more flexible command matching.
- Add support for launching desktop applications.
- Explore offline speech recognition.
- Introduce a graphical user interface.

## 👨‍💻 Author

**Nand Kishor Pandey**

- LinkedIn: [Nand Kishor Pandey](https://linkedin.com/in/nand-kishor-pandey-b22523351)

---

*Built as a hands-on Python project to explore speech recognition, automation, and system integration.*
