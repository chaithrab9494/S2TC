import os
from flask import Flask, render_template, Response, redirect, url_for, request, jsonify, session
from werkzeug.security import generate_password_hash, check_password_hash
import speech_recognition as sr

app = Flask(__name__, static_url_path='/static', static_folder='static')
app.secret_key = 'your_secret_key'
recognizer = sr.Recognizer()
recognition_paused = False  # Flag to control recognition state


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/mainpage')
def mainpage():
    return render_template('mainpage.html')

@app.route('/readme')
def readme():
    return render_template('readme.html')



@app.route('/realtime')
def realtime():
    return render_template('realtime.html')

@app.route('/audio')
def audio():
    return render_template('audio.html')


def recognize_real_time_voice(language_code):
    global recognition_paused
    with sr.Microphone() as source:
        print(f"Speak something in {language_code}")
        recognizer.adjust_for_ambient_noise(source)
        while True:
            if recognition_paused:
                continue
            audio = recognizer.listen(source)
            try:
                recognized_text = recognizer.recognize_google(audio, language=language_code)
                print(f"You said in {language_code}: {recognized_text}")
                return recognized_text
            except sr.UnknownValueError:
                return "Could not understand the audio."
            except sr.RequestError as e:
                return f"Error with the request: {e}"

@app.route('/recognize_realtime', methods=['POST'])
def recognize_realtime():
    if 'language' in request.form:
        language_code = request.form['language']
        recognized_text = recognize_real_time_voice(language_code)
        return jsonify({"text": recognized_text})
    else:
        return jsonify({"text": "Language not specified"})


def save_audio_file(audio_file):
    audio_file_path = "uploaded_audio.wav"
    audio_file.save(audio_file_path)
    return audio_file_path

def recognize_audio_file(audio_file_path, language_code):
    with sr.AudioFile(audio_file_path) as source:
        audio_data = recognizer.record(source)
    try:
        recognized_text = recognizer.recognize_google(audio_data, language=language_code)
        print(f"Recognized text in {language_code}: {recognized_text}")
        return recognized_text
    except sr.UnknownValueError:
        return "Could not understand the audio."
    except sr.RequestError as e:
        return f"Error with the request: {e}"



@app.route('/recognize_audio', methods=['POST'])
def recognize_audio():
    if 'language' in request.form:
        language_code = request.form['language']
        audio_file = request.files['audio_file']
        audio_file_path = save_audio_file(audio_file)
        recognized_text = recognize_audio_file(audio_file_path, language_code)
        os.remove(audio_file_path)
        return jsonify({"text": recognized_text})
    else:
        return jsonify({"text": "Language not specified"})



users = {
    'user1': {'username': 'user1', 'password': generate_password_hash('password1')},
    'user2': {'username': 'user2', 'password': generate_password_hash('password2')}
}


@app.route('/login', methods=['GET', 'POST'])
def login():
    success = False  # Initialize success variable
    error = None  # Initialize error message variable

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = users.get(username)

        if user:
            # Check password only if the user exists
            if check_password_hash(user['password'], password):
                session['username'] = username
                success = True  # Set success to True if login is successful
                return redirect(url_for('mainpage'))  # Redirect to the 'index' page
            else:
                error = 'Invalid password or username'  # Set an error message for incorrect password
        else:
            error = 'Username not found'  # Set an error message for unknown username

    return render_template('login.html', success=success, error=error)



@app.route('/register', methods=['GET', 'POST'])
def register():
    success = False  # Initialize success variable

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        confirm_password = request.form.get('confirm_password')

       # Perform server-side validation
        if (len(password) != 8) or not (
                any(c.isalpha() for c in password) or any(c.isdigit() for c in password) or any(
            c in "@#$%^&+=" for c in password)):
            error = "Invalid registration details. Please check your password."
            return render_template('register.html',error = error)
        # Check if the password and confirm_password match
        if password != confirm_password:
            error = 'Passwords do not match'
            return render_template('register.html', error=error)

        if username in users:
            return render_template('register.html', error='Username already exists')

        users[username] = {'username': username, 'password': generate_password_hash(password)}
        success = True  # Set success to True if registration is successful

    return render_template('register.html', success=success)


@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
