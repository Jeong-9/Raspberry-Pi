from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import lgpio, atexit

app = Flask(__name__,
            static_folder="dist",
            static_url_path="")
CORS(app)

h = lgpio.gpiochip_open(0)
PIN = 18

lgpio.gpio_claim_output(h, PIN)
led_state = False

@app.route("/")
def serve():
    return send_from_directory(app.static_folder, "index.html")

@app.route("/led/on")
def led_on():
    global led_state
    lgpio.gpio_write(h, PIN, 1)
    led_state = True
    return jsonify({"result": "success", "state": "on"})

@app.route("/led/off")
def led_off():
    global led_state
    lgpio.gpio_write(h, PIN, 0)
    led_state = False
    return jsonify({"result": "success", "state": "off"})

@app.route("/led/blink")
def led_blink():
    global led_state
 
    for i in range(5):
        lgpio.gpio_write(h, PIN, 1) # LED ON
        time.sleep(0.5)
        lgpio.gpio_write(h, PIN, 0) # LED OFF
        time.sleep(0.5)
 
    led_state = False
    return jsonify({"result": "success", "state": "off"})

@app.route("/status")
def status():
    return jsonify({"state": "on" if led_state else "off"})

def cleanup():
    lgpio.gpio_write(h, PIN, 0)
    lgpio.gpiochip_close(h)

# 종료 시 정리
atexit.register(lambda: cleanup())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)