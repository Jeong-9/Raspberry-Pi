import lgpio
import time
import atexit
# GPIO 칩 열기
h = lgpio.gpiochip_open(0)

# 제어할핀번호
PIN = 18

# 출력모드설정
lgpio.gpio_claim_output(h, PIN)

# 종료시 GPIO 닫기
atexit.register(lambda: lgpio.gpiochip_close(h))

# LED ON/OFF 반복
for i in range(5):
    lgpio.gpio_write(h, PIN, 1) # LED ON
    time.sleep(0.5)
    lgpio.gpio_write(h, PIN, 0) # LED OFF
    time.sleep(0.5)