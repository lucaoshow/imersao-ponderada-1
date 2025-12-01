import serial
import serial.tools.list_ports
import threading
from fastapi import FastAPI
from fastapi.responses import JSONResponse, FileResponse
import uvicorn

app = FastAPI()

# Serve static index.html at "/"
@app.get("/")
def index():
    return FileResponse("static/index.html")

# ----------------- Serial Setup -----------------
def find_pico_port():
    ports = serial.tools.list_ports.comports()
    for p in ports:
        if "Pico" in p.description or "Board" in p.description or "USB Serial Device" in p.description:
            return p.device
    return None

pico_port = find_pico_port()
if not pico_port:
    print("❌ Pico not found!")
    exit()

print("✔ Using Pico on:", pico_port)
ser = serial.Serial(pico_port, baudrate=115200, timeout=0.1)

# Store latest message from Pico
latest_message = {"message": None}

# Background thread to read Pico output
def serial_reader():
    while True:
        try:
            line = ser.readline().decode().strip()
            if line:
                print("[PICO]", line)
                latest_message["message"] = line
        except:
            pass

threading.Thread(target=serial_reader, daemon=True).start()

# ----------------- API -----------------
@app.get("/start")
def start_round():
    ser.write(b"START\n")
    return {"status": "sent"}

@app.get("/listen")
def listen():
    return JSONResponse(latest_message)

# ----------------- Run -----------------
uvicorn.run(app, host="0.0.0.0", port=8000)
