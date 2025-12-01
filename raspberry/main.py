from machine import Pin
import time
import urandom
import sys
import select

btn_p1 = Pin(12, Pin.IN, Pin.PULL_UP)
btn_p2 = Pin(13, Pin.IN, Pin.PULL_UP)
led_ready = Pin(14, Pin.OUT)
led_go = Pin(15, Pin.OUT)

print("READY")

while True:
    # Non-blocking check for input from PC
    if select.select([sys.stdin], [], [], 0)[0]:
        line = sys.stdin.readline().strip()
    else:
        line = None

    if line == "START":
        print("PREPARE")
        # Round start
        led_ready.on()
        delay = urandom.uniform(1.5, 10.0)
        time.sleep(delay)
        led_ready.off()

        print("GO")
        led_go.on()
        start_time = time.ticks_ms()

        winner = None
        reaction_time = None

        while True:
            if not btn_p1.value():
                winner = "P1"
                reaction_time = time.ticks_diff(time.ticks_ms(), start_time)
                break
            if not btn_p2.value():
                winner = "P2"
                reaction_time = time.ticks_diff(time.ticks_ms(), start_time)
                break

        led_go.off()
        print(f"WINNER:{winner},TIME:{reaction_time}")

