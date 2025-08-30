from flask import Flask, render_template
import threading
from detect import start_detection, stop_detection

app = Flask(__name__)
detection_thread = None

@app.route('/')
def home():
    return render_template('dashboard.html')

@app.route('/start')
def start():
    global detection_thread
    if not detection_thread or not detection_thread.is_alive():
        detection_thread = threading.Thread(target=start_detection)
        detection_thread.start()
        return "Detection started!"
    return "Detection is already running."

@app.route('/stop')
def stop():
    stop_detection()  # Call the function to stop detection
    return "Detection stopped."

if __name__ == '__main__':
    app.run(debug=True)