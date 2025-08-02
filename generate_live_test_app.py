# File: generate_live_test_app.py

import os

def write_file(filename, content):
    dir_name = os.path.dirname(filename)
    if dir_name:
        os.makedirs(dir_name, exist_ok=True)
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

def main():
    write_file("app.py", APP_PY)
    write_file("agents/__init__.py", "")
    write_file("agents/agent1.py", AGENT1)
    write_file("agents/agent2.py", AGENT2)
    write_file("agents/agent3.py", AGENT3)
    write_file("templates/index.html", INDEX_HTML)
    write_file("static/main.js", MAIN_JS)
    write_file("README.md", README)

    print("\u2705 Project files generated in current root directory.")

APP_PY = '''from flask import Flask, render_template, jsonify, request
from agents import agent1, agent2, agent3
import threading
import time
from datetime import datetime

app = Flask(__name__)

status = {"running": False}
agents = [agent1, agent2, agent3]
log_file = "test_log.txt"

results = []

def log_result(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {message}"
    results.append(line)
    with open(log_file, "a") as f:
        f.write(line + "\\n")  

def run_tests():
    for agent in agents:
        if not status["running"]:
            break
        result = agent.run_test()
        print(result)
        log_result(result)
        time.sleep(1)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/start", methods=["POST"])
def start():
    if not status["running"]:
        status["running"] = True
        threading.Thread(target=run_tests).start()
        return jsonify({"message": "Tests started."})
    return jsonify({"message": "Already running."})

@app.route("/stop", methods=["POST"])
def stop():
    status["running"] = False
    return jsonify({"message": "Tests stopped."})

@app.route("/status")
def get_status():
    return jsonify({"running": status["running"], "log": results})

if __name__ == "__main__":
    app.run(debug=True)
'''

AGENT1 = '''import subprocess

ROLE = "Agent 1"
DESCRIPTION = "Verifies connectivity to 8.8.8.8 (Google DNS)."

def run_test():
    try:
        output = subprocess.run(["ping", "-c", "1", "8.8.8.8"], capture_output=True, timeout=3)
        return f"{ROLE} - {DESCRIPTION} - {'PASSED' if output.returncode == 0 else 'FAILED'}"
    except Exception as e:
        return f"{ROLE} - {DESCRIPTION} - ERROR: {e}"
'''

AGENT2 = '''import requests

ROLE = "Agent 2"
DESCRIPTION = "Checks HTTP GET response from httpbin.org."

def run_test():
    try:
        response = requests.get("https://httpbin.org/get", timeout=3)
        return f"{ROLE} - {DESCRIPTION} - {'PASSED' if response.status_code == 200 else 'FAILED'}"
    except Exception as e:
        return f"{ROLE} - {DESCRIPTION} - ERROR: {e}"
'''

AGENT3 = '''import requests

ROLE = "Agent 3"
DESCRIPTION = "Validates that example.com contains expected text."

def run_test():
    try:
        response = requests.get("https://example.com", timeout=3)
        if "Example Domain" in response.text:
            return f"{ROLE} - {DESCRIPTION} - PASSED"
        else:
            return f"{ROLE} - {DESCRIPTION} - FAILED"
    except Exception as e:
        return f"{ROLE} - {DESCRIPTION} - ERROR: {e}"
'''

INDEX_HTML = '''<!DOCTYPE html>
<html>
<head>
    <title>Live Test Agents</title>
    <script src="/static/main.js"></script>
    <style>
        body { font-family: sans-serif; margin: 2em; }
        button { margin: 0.5em; padding: 1em; font-size: 1em; }
        .output { margin-top: 1em; white-space: pre-line; border: 1px solid #ccc; padding: 1em; background: #f9f9f9; }
    </style>
</head>
<body>
    <h1>Live Test Control Panel</h1>
    <button onclick="startTests()">Start</button>
    <button onclick="stopTests()">Stop</button>
    <div class="output" id="output"></div>
</body>
</html>
'''

MAIN_JS = '''function startTests() {
    fetch("/start", { method: "POST" })
        .then(res => res.json())
        .then(data => {
            logOutput(data.message);
            pollStatus();
        });
}

function stopTests() {
    fetch("/stop", { method: "POST" })
        .then(res => res.json())
        .then(data => logOutput(data.message));
}

function logOutput(msg) {
    const output = document.getElementById("output");
    output.textContent += msg + "\\n";  // Properly escaped newline
}

function pollStatus() {
    const interval = setInterval(() => {
        fetch("/status")
            .then(res => res.json())
            .then(data => {
                document.getElementById("output").textContent = data.log.join("\\n");
                if (!data.running) {
                    clearInterval(interval);
                    logOutput("\\nTest sequence complete or stopped.");
                }
            });
    }, 3000);
}
'''

README = '''# Live Test Agents App
run real time tests
generates test_log.txt
manual test control
## 📆 Structure

```
├── app.py
├── agents/
│   ├── __init__.py
│   ├── agent1.py
│   ├── agent2.py
│   └── agent3.py
├── static/
│   └── main.js
├── templates/
│   └── index.html
└── README.md
```

## 🚀 How to Run

```bash
python generate_live_test_app.py
pip install flask requests-(root-folder)
python app.py
```

Then visit [http://localhost:5000](http://localhost:5000)

Logs saved to `test_log.txt` with timestamps.

'''

if __name__ == "__main__":
    main()
