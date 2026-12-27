# Speech to Text Converter

## Project Overview

This project is a Speech to Text Converter that uses an ASR (Automatic Speech Recognition) engine and API integration to convert spoken words into text.

It was developed as a major project using Python for backend development and HTML, CSS, JavaScript, and Bootstrap for frontend development.

The application aims to recognize spoken words, process audio input, and display the converted text through a web interface.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- Bootstrap
- Speech Recognition API

## Python Libraries Used

| Library | Purpose |
|---|---|
| `os` | File and directory management. |
| `Flask` | Develops and manages the web application. |
| `render_template` | Loads HTML templates. |
| `Response` | Returns HTTP responses. |
| `redirect` | Redirects users to another route. |
| `url_for` | Generates application URLs. |
| `request` | Handles incoming user requests. |
| `jsonify` | Returns JSON responses. |
| `session` | Manages user session data. |
| `generate_password_hash` | Creates secure password hashes. |
| `check_password_hash` | Verifies password hashes. |
| `SpeechRecognition` | Processes speech input and recognizes spoken words. |

### Import Statements

```python
import os
from flask import Flask, render_template, Response, redirect, url_for, request, jsonify, session
from werkzeug.security import generate_password_hash, check_password_hash
import speech_recognition as sr
```

## Project Folder Structure

```text
Speech recognition/
│
├── static/
│
├── templates/
│
├── uploads/
│
├── README.md
│
└── main.py
```

## Folder Description

- **static:** Stores frontend static files such as CSS, JavaScript, and images.
- **templates:** Stores HTML files used for the web interface.
- **uploads:** Stores uploaded audio or other files.
- **README.md:** Contains project documentation and setup instructions.
- **main.py:** Main Python file containing the Flask application logic and speech recognition functionality.

## Installation and Setup

### Prerequisites
- Python 3.x
- pip (Python Package Installer)

### Install Required Libraries

```bash
pip install Flask SpeechRecognition Werkzeug
```

### Run the Application

```bash
python main.py
```

Open the local URL displayed in the terminal to access the application.

## Project Objective

The objective of this project is to demonstrate how Automatic Speech Recognition technology can be integrated into a Python-based web application to convert speech into readable text.
