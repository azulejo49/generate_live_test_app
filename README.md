# Live Test Agents App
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

