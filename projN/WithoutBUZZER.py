import lgpio
import time

CHIP = 0
PIR_PIN = 17

h = lgpio.gpiochip_open(CHIP)
lgpio.gpio_claim_input(h, PIR_PIN)

print("PIR 상태 확인 시작")
print("전원 넣고 30초 정도 예열 기다려 보기")

try:
    while True:
        state = lgpio.gpio_read(h, PIR_PIN)
        print("PIR 상태 =", state)
        time.sleep(0.5)
except KeyboardInterrupt:
    print("종료")
finally:
    lgpio.gpiochip_close(h)