PATCH (1.0)

from flask import Flask, request, render_template_string
import json
import os
import urllib.parse

app = Flask(__name__)

# ==========================================
# TWILIO SANDBOX CONFIGURATION
# ==========================================
# The standard Twilio Sandbox Number
TWILIO_BOT_NUMBER = "14155238886" 

# CHANGE THIS to your actual Twilio Sandbox join phrase!
JOIN_CODE = "join lack-appropriate" 

# This creates the magic link that opens WhatsApp automatically
WA_DEEP_LINK = f"https://wa.me/{TWILIO_BOT_NUMBER}?text={urllib.parse.quote(JOIN_CODE)}"

# ==========================================
# FILE SETUP
# ==========================================
current_dir = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(current_dir, "subscribers.json")

# --- HTML TEMPLATE ---
HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Smart Surveillance | Security Alerts</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-gradient: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
            --card-bg: rgba(20, 25, 30, 0.6);
            --card-border: rgba(255, 255, 255, 0.1);
            --primary: #25D366; 
            --primary-hover: #1ebd55;
            --text-main: #ffffff;
            --text-muted: #a0aec0;
        }

        body { 
            font-family: 'Inter', sans-serif; 
            background: var(--bg-gradient); 
            color: var(--text-main); 
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
            overflow: hidden;
        }

        .container { 
            width: 100%;
            max-width: 420px; 
            background: var(--card-bg); 
            padding: 40px 30px; 
            border-radius: 16px; 
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3); 
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid var(--card-border);
            text-align: center;
        }

        .icon { font-size: 48px; margin-bottom: 10px; }
        h2 { margin: 0 0 10px 0; font-weight: 600; }
        p { color: var(--text-muted); font-size: 14px; line-height: 1.5; margin-bottom: 25px; }

        input[type="text"] { 
            width: 100%; padding: 14px 16px; margin-bottom: 15px; 
            background: rgba(0, 0, 0, 0.2); border: 1px solid var(--card-border); 
            border-radius: 8px; font-size: 16px; color: white; box-sizing: border-box;
        }
        input[type="text"]:focus { outline: none; border-color: var(--primary); }

        input[type="submit"], .btn { 
            width: 100%; background-color: var(--primary); color: white; 
            border: none; padding: 14px 20px; font-size: 16px; border-radius: 8px; 
            cursor: pointer; font-weight: 600; text-decoration: none; display: inline-block;
            box-sizing: border-box; transition: all 0.3s ease; margin-bottom: 10px;
        }
        input[type="submit"]:hover, .btn:hover { background-color: var(--primary-hover); transform: translateY(-2px); }

        .btn-secondary { background-color: transparent; border: 1px solid var(--card-border); }
        .btn-secondary:hover { background-color: rgba(255,255,255,0.1); transform: none; }

        .text-success { color: var(--primary); font-weight: 600; }
        .text-warning { color: #ffaa00; font-weight: 600; }
        
        .step-badge {
            background: rgba(37, 211, 102, 0.2);
            color: var(--primary);
            padding: 4px 10px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: bold;
            display: inline-block;
            margin-bottom: 10px;
        }
    </style>
</head>
<body>
    <div class="container">
        
        {% if state == 'form' %}
            <div class="icon">🛡️</div>
            <h2>Security Alerts</h2>
            <p>Connect your WhatsApp to receive live intrusion detection notifications.</p>
            
            <form action="/subscribe" method="POST">
                <input type="text" name="phone_number" placeholder="Enter number (e.g., +9183499xxxxx)" required>
                <input type="submit" value="Step 1: Register Device">
            </form>

        {% elif state == 'success' %}
            <div class="step-badge">Almost Done!</div>
            <h2>Final Step</h2>
            <p>Your number <span class="text-success">{{ number }}</span> is registered in the database.</p>
            <p>To finalize the connection, tap the button below to open WhatsApp and send the activation code to our bot.</p>
            
            <a href="{{ wa_link }}" class="btn" target="_blank">Step 2: Activate in WhatsApp</a>
            
            <br><br>
            <a href="/" class="btn btn-secondary">Return to Dashboard</a>

        {% elif state == 'exists' %}
            <div class="icon">ℹ️</div>
            <h2>Already Active</h2>
            <p>The number <span class="text-warning">{{ number }}</span> is already receiving security alerts from this system.</p>
            <a href="/" class="btn">Return to Dashboard</a>
        {% endif %}

    </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_PAGE, state='form')

@app.route("/subscribe", methods=["POST"])
def subscribe():
    new_number = request.form.get("phone_number").strip()
    
    if not new_number.startswith("+"):
        new_number = "+" + new_number
    if not new_number.startswith("whatsapp:"):
        new_number = "whatsapp:" + new_number

    try:
        with open(DB_FILE, "r") as file:
            subscribers = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        subscribers = []

    if new_number in subscribers:
        return render_template_string(HTML_PAGE, state='exists', number=new_number)

    subscribers.append(new_number)
    with open(DB_FILE, "w") as file:
        json.dump(subscribers, file, indent=4)

    # We now pass the wa_link variable to the HTML template so the button works
    return render_template_string(HTML_PAGE, state='success', number=new_number, wa_link=WA_DEEP_LINK)

if __name__ == "__main__":
    print("[*] Starting Web Dashboard on http://127.0.0.1:5000")
    app.run(debug=True, port=5000)

PATCH (1.1)

import cv2
import time
import imutils
import threading
import os
import pygame
import face_recognition 
import json
import urllib.parse
from flask import Flask, request, render_template_string, Response
from ultralytics import YOLO
from twilio.rest import Client

TWILIO_SID = 'AC5130955610009d637c82e843c5cded18'
TWILIO_TOKEN = 'e5c4a85891bccab02691b985a7debf3f'
TWILIO_WHATSAPP_SENDER = 'whatsapp:+14155238886'
JOIN_CODE = "join lack-appropriate" 
WA_DEEP_LINK = f"https://wa.me/{TWILIO_WHATSAPP_SENDER.split(':')[1]}?text={urllib.parse.quote(JOIN_CODE)}"

twilio_client = Client(TWILIO_SID, TWILIO_TOKEN)
model = YOLO('yolo11n.pt') 
pygame.mixer.init()

current_dir = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(current_dir, "subscribers.json")
trusted_faces_dir = os.path.join(current_dir, "trusted_faces")
intruders_dir = os.path.join(current_dir, "intruders")

for folder in [trusted_faces_dir, intruders_dir]:
    if not os.path.exists(folder):
        os.makedirs(folder)

trusted_encodings_list = []
trusted_names_list = []
for filename in os.listdir(trusted_faces_dir):
    if filename.endswith((".jpg", ".jpeg", ".png")):
        path = os.path.join(trusted_faces_dir, filename)
        name = os.path.splitext(filename)[0].replace("_", " ") 
        try:
            img = face_recognition.load_image_file(path)
            encodings = face_recognition.face_encodings(img)
            if len(encodings) > 0:
                trusted_encodings_list.append(encodings[0])
                trusted_names_list.append(name)
        except Exception:
            pass

output_frame = None
lock = threading.Lock()

alarm = False
alarm_mode = True  
alarm_counter = 0
last_message_time = 0.0
MESSAGE_COOLDOWN = 120 

def trigger_alarm(snapshot_frame):
    global alarm, last_message_time, alarm_counter
    current_time_sec = time.time()
    image_filename = "unknown.jpg" 
    
    try:
        timestamp = time.strftime('%Y%m%d_%H%M%S')
        image_filename = f"intruder_{timestamp}.jpg"
        image_path = os.path.join(intruders_dir, image_filename)
        cv2.imwrite(image_path, snapshot_frame)
    except Exception:
        pass

    if current_time_sec - last_message_time >= MESSAGE_COOLDOWN:
        current_time_str = time.strftime('%I:%M %p on %b %d, %Y')
        alert_text = f"⚠️ *SECURITY ALERT* ⚠️\nUnknown Intruder detected by your surveillance system at {current_time_str}.\n\nA snapshot has been saved locally as {image_filename}."
        
        try:
            with open(DB_FILE, "r") as file:
                alert_recipients = json.load(file)
        except Exception:
            alert_recipients = [] 

        for recipient_number in alert_recipients:
            try:
                twilio_client.messages.create(from_=TWILIO_WHATSAPP_SENDER, body=alert_text, to=recipient_number)
            except Exception:
                pass
                
        last_message_time = current_time_sec 

    try:
        audio_path = os.path.join(current_dir, "alarm.wav")
        pygame.mixer.music.load(audio_path)
        pygame.mixer.music.play(loops=2)
        while pygame.mixer.music.get_busy() and alarm_mode:
            time.sleep(0.1)
        pygame.mixer.music.stop()
    except Exception:
        pass
            
    alarm_counter = 0 
    alarm = False

def run_surveillance():
    global output_frame, lock, alarm, alarm_mode, alarm_counter
    
    cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    _, start_frame = cap.read()
    start_frame = imutils.resize(start_frame, width=500)
    start_frame = cv2.cvtColor(start_frame, cv2.COLOR_BGR2GRAY)
    start_frame = cv2.GaussianBlur(start_frame, (21, 21), 0)

    process_this_frame = True
    current_face_locations = []
    current_face_names = []

    print("[*] Camera warming up and surveillance started...")

    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        result = model(frame, verbose=False)
        person_detected = False
        for r in result:
            for box in r.boxes:
                if int(box.cls[0]) == 0:  
                    person_detected = True
                    break 

        yolo_frame = result[0].plot()
        motion_frame = imutils.resize(frame, width=500)
        
        if alarm_mode:
            frame_bw = cv2.cvtColor(motion_frame, cv2.COLOR_BGR2GRAY)
            frame_bw = cv2.GaussianBlur(frame_bw, (5, 5), 0)
            difference = cv2.absdiff(frame_bw, start_frame)
            threshold = cv2.threshold(difference, 25, 255, cv2.THRESH_BINARY)[1]
            start_frame = frame_bw 

            if threshold.sum() > 200 and person_detected:
                if process_this_frame:
                    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
                    rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)
                    current_face_locations = face_recognition.face_locations(rgb_small_frame)
                    face_encodings = face_recognition.face_encodings(rgb_small_frame, current_face_locations)
                    
                    current_face_names = []
                    current_frame_has_trusted = False
                    
                    for face_encoding in face_encodings:
                        matches = face_recognition.compare_faces(trusted_encodings_list, face_encoding)
                        detected_name = "Unknown"
                        if True in matches:
                            first_match_index = matches.index(True)
                            detected_name = trusted_names_list[first_match_index]
                            current_frame_has_trusted = True 
                        current_face_names.append(detected_name)

                process_this_frame = not process_this_frame
                
                for (top, right, bottom, left), detected_name in zip(current_face_locations, current_face_names):
                    top *= 4; right *= 4; bottom *= 4; left *= 4
                    face_is_trusted = (detected_name != "Unknown")
                    box_color = (0, 255, 0) if face_is_trusted else (0, 0, 255)
                    cv2.rectangle(yolo_frame, (left, top), (right, bottom), box_color, 2)
                    cv2.rectangle(yolo_frame, (left, bottom - 30), (right, bottom), box_color, cv2.FILLED)
                    cv2.putText(yolo_frame, detected_name, (left + 6, bottom - 6), cv2.FONT_HERSHEY_DUPLEX, 0.6, (255, 255, 255), 1)
                
                if current_frame_has_trusted:
                    alarm_counter = 0 
                    cv2.putText(yolo_frame, "TRUSTED PRESENCE", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                else:
                    alarm_counter += 1
                    cv2.putText(yolo_frame, "UNKNOWN DETECTED", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
            else:
                if alarm_counter > 0:
                    alarm_counter -= 1

        if alarm_counter > 20:
            if not alarm:
                alarm = True
                threading.Thread(target=trigger_alarm, args=(yolo_frame.copy(),), daemon=True).start()

        with lock:
            output_frame = yolo_frame.copy()

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Smart Surveillance | Dashboard</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-gradient: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
            --card-bg: rgba(20, 25, 30, 0.6);
            --card-border: rgba(255, 255, 255, 0.1);
            --primary: #25D366; 
            --primary-hover: #1ebd55;
            --text-main: #ffffff;
            --text-muted: #a0aec0;
        }
        body { font-family: 'Inter', sans-serif; background: var(--bg-gradient); color: var(--text-main); display: flex; justify-content: center; align-items: center; min-height: 100vh; margin: 0; padding-top: 80px; padding-bottom: 20px;}
        
        .navbar { position: fixed; top: 0; left: 0; width: 100%; background: rgba(15, 32, 39, 0.8); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); padding: 15px 40px; display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--card-border); z-index: 1000; box-sizing: border-box; }
        .navbar .logo { font-weight: 700; font-size: 18px; color: white; display: flex; align-items: center; gap: 8px; }
        .navbar .nav-links a { color: var(--text-muted); text-decoration: none; margin-left: 24px; font-weight: 600; font-size: 15px; transition: color 0.3s; }
        .navbar .nav-links a:hover, .navbar .nav-links a.active { color: var(--primary); }
        
        .container { width: 100%; max-width: 600px; background: var(--card-bg); padding: 30px; border-radius: 16px; box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3); backdrop-filter: blur(12px); border: 1px solid var(--card-border); text-align: center; margin: 0 20px;}
        .video-container { width: 100%; border-radius: 8px; overflow: hidden; border: 2px solid var(--card-border); background: #000; position: relative;}
        img.live-feed { width: 100%; height: auto; display: block; }
        h2 { margin: 0 0 10px 0; font-weight: 600; }
        p { color: var(--text-muted); font-size: 14px; margin-bottom: 20px; }
        input[type="text"] { width: 100%; padding: 14px 16px; margin-bottom: 15px; background: rgba(0, 0, 0, 0.2); border: 1px solid var(--card-border); border-radius: 8px; font-size: 16px; color: white; box-sizing: border-box; }
        input[type="text"]:focus { outline: none; border-color: var(--primary); }
        input[type="submit"], .btn { width: 100%; background-color: var(--primary); color: white; border: none; padding: 14px 20px; font-size: 16px; border-radius: 8px; cursor: pointer; font-weight: 600; text-decoration: none; display: inline-block; box-sizing: border-box; transition: all 0.3s ease; margin-bottom: 10px; }
        input[type="submit"]:hover, .btn:hover { background-color: var(--primary-hover); transform: translateY(-2px); }
        .btn-secondary { background-color: transparent; border: 1px solid var(--card-border); }
        .btn-secondary:hover { background-color: rgba(255,255,255,0.1); transform: none; }
        .text-success { color: var(--primary); font-weight: 600; }
        .text-warning { color: #ffaa00; font-weight: 600; }
        .live-badge { position: absolute; top: 15px; left: 15px; background: rgba(220, 38, 38, 0.9); color: white; padding: 4px 10px; border-radius: 6px; font-size: 12px; font-weight: bold; animation: pulse 2s infinite; letter-spacing: 1px;}
        @keyframes pulse { 0% { opacity: 1; } 50% { opacity: 0.7; } 100% { opacity: 1; } }
    </style>
</head>
<body>
    <nav class="navbar">
        <div class="logo">🛡️ SmartGuard</div>
        <div class="nav-links">
            <a href="/" class="{% if page == 'home' %}active{% endif %}">Dashboard</a>
            <a href="/camera" class="{% if page == 'camera' %}active{% endif %}">Live Camera</a>
        </div>
    </nav>

    <div class="container">
        {% if page == 'camera' %}
            <div class="video-container">
                <img src="/video_feed" class="live-feed" alt="Camera disconnected or loading...">
                <div class="live-badge">● LIVE</div>
            </div>
            
        {% elif page == 'home' %}
            {% if state == 'form' %}
                <h2>Alert Dashboard</h2>
                <p>Connect your WhatsApp to receive alerts for this camera system.</p>
                <form action="/subscribe" method="POST">
                    <input type="text" name="phone_number" placeholder="Enter number (e.g., +918349954660)" required>
                    <input type="submit" value="Step 1: Register Device">
                </form>

            {% elif state == 'success' %}
                <h2>Final Step</h2>
                <p>Number <span class="text-success">{{ number }}</span> registered. Tap below to finalize the connection.</p>
                <a href="{{ wa_link }}" class="btn" target="_blank">Step 2: Activate in WhatsApp</a>
                <br><br><a href="/" class="btn btn-secondary">Return to Dashboard</a>

            {% elif state == 'exists' %}
                <h2>Already Active</h2>
                <p>The number <span class="text-warning">{{ number }}</span> is already receiving alerts.</p>
                <a href="/" class="btn btn-secondary">Return to Dashboard</a>
            {% endif %}
        {% endif %}
    </div>
</body>
</html>
"""

def generate_video_stream():
    global output_frame, lock
    while True:
        with lock:
            if output_frame is None:
                continue
            (flag, encodedImage) = cv2.imencode(".jpg", output_frame)
            if not flag:
                continue
        
        yield(b'--frame\r\n' b'Content-Type: image/jpeg\r\n\r\n' + bytearray(encodedImage) + b'\r\n')
        time.sleep(0.05)

@app.route("/")
def home():
    return render_template_string(HTML_PAGE, page='home', state='form')

@app.route("/camera")
def camera():
    return render_template_string(HTML_PAGE, page='camera')

@app.route("/video_feed")
def video_feed():
    return Response(generate_video_stream(), mimetype="multipart/x-mixed-replace; boundary=frame")

@app.route("/subscribe", methods=["POST"])
def subscribe():
    new_number = request.form.get("phone_number").strip()
    if not new_number.startswith("+"): new_number = "+" + new_number
    if not new_number.startswith("whatsapp:"): new_number = "whatsapp:" + new_number

    try:
        with open(DB_FILE, "r") as file: subscribers = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        subscribers = []

    if new_number in subscribers:
        return render_template_string(HTML_PAGE, page='home', state='exists', number=new_number)

    subscribers.append(new_number)
    with open(DB_FILE, "w") as file: json.dump(subscribers, file, indent=4)

    return render_template_string(HTML_PAGE, page='home', state='success', number=new_number, wa_link=WA_DEEP_LINK)

if __name__ == "__main__":
    t = threading.Thread(target=run_surveillance)
    t.daemon = True
    t.start()

    print("[*] Starting Web Dashboard on http://127.0.0.1:5000")
    app.run(debug=True, port=5000, use_reloader=False)