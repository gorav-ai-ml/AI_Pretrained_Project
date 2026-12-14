# AURA -- Personal AI Voice Assistant

AURA is a Python-based personal AI assistant with a graphical interface,
Gemini-powered responses, voice interaction, productivity utilities,
document and image assistance, and a Telegram bot integration. It is
designed to support Hindi, English, and Hinglish conversations.

## Features

-   **Gemini AI conversation:** AI responses through Google's Gemini
    API.
-   **Graphical interface:** Desktop GUI for interacting with AURA.
-   **Voice interaction:** Speech recognition and text-to-speech.
-   **PDF assistance:** Read PDF documents and ask questions about their
    content.
-   **Image and face features:** Image handling and face-authentication
    functionality.
-   **Productivity:** Calculator, notes, reminders, file search/opening,
    and screenshots.
-   **System utilities:** Date/time, battery, internet status, system
    information, and volume control.
-   **Online tools:** Weather and web search.
-   **Telegram integration:** Chat with AURA through the Telegram bot.

Feature availability can depend on local configuration, permissions,
internet access, and installed dependencies.

## Technology Stack

  Area                         Technologies
  ---------------------------- -----------------------------------
  Programming language         Python
  AI                           Google Gemini API, `google-genai`
  GUI                          Tkinter
  Speech input                 SpeechRecognition, PyAudio
  Speech output                pyttsx3
  PDF processing               PyPDF2
  Computer vision and images   OpenCV, Pillow
  Configuration                python-dotenv
  HTTP requests                requests
  System utilities             psutil
  Desktop automation           pyautogui
  Telegram bot                 python-telegram-bot

## Project Structure

``` text
AI_Pretrained_Project/
├── core/
│   ├── telegram/
│   │   └── bot.py
│   ├── voice/
│   │   ├── features/
│   │   │   ├── data/
│   │   │   ├── battery.py
│   │   │   ├── calculator.py
│   │   │   ├── commands.py
│   │   │   ├── face_auth.py
│   │   │   ├── internet_status.py
│   │   │   ├── pdf_reader.py
│   │   │   ├── productivity.py
│   │   │   ├── screenshot.py
│   │   │   ├── system_info.py
│   │   │   ├── volume_control.py
│   │   │   ├── weather.py
│   │   │   └── web_search.py
│   │   ├── listen.py
│   │   └── speak.py
│   ├── assistant.py
│   ├── brain.py
│   ├── logger.py
│   └── memory.py
├── config.py
├── gui.py
├── main.py
├── productivity_backup.py
├── requirements.txt
├── .gitignore
└── .env                 # Local secrets; never upload
```

## Requirements

-   Python installed on your computer.
-   Internet connection for Gemini and online features.
-   A Gemini API key.
-   Microphone and speaker access for voice features.

## Installation

Clone or download the repository, open its folder in VS Code, and create
a virtual environment:

``` powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

``` powershell
pip install -r requirements.txt
```

## Environment Configuration

Create a `.env` file in the project root and add your own credentials:

``` env
GEMINI_API_KEY=your_gemini_api_key
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
TELEGRAM_ALLOWED_USER_ID=your_telegram_user_id
```

Replace the example values on your own computer. Never commit `.env` or
share API keys and bot tokens. Ensure `.env` is listed in `.gitignore`.
A `.env.example` file may be shared only with placeholder values.

## Run AURA

From the project root, run:

``` powershell
.\.venv\Scripts\python.exe main.py
```

On Windows, you can also create a desktop shortcut that launches the
same Python executable with `main.py`.

## Run the Telegram Bot

Open a separate terminal in the project root:

``` powershell
.\.venv\Scripts\python.exe -m core.telegram.bot
```

Keep the bot token private and restrict bot access using the configured
allowed user ID.

## Privacy and Security

-   Keep `.env`, API keys, bot tokens, and personal identifiers private.
-   Do not upload secrets to GitHub.
-   Revoke and replace credentials if they are exposed.
-   Review `.gitignore` before publishing the repository.

## Future Improvements

-   Continue improving voice conversation reliability.
-   Expand assistant capabilities and integrations.
-   Add project screenshots and more detailed usage examples.
-   Add automated tests and additional setup documentation.

## Author

**Gorav Garasiya**

## Project Status

AURA is an actively developed personal AI assistant project. Update this
README as features and setup requirements change.
