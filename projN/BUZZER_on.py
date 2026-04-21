import lgpio
import time

#GPIO 칩 열기 (라즈베리파이5는 gpiochip4 사용)
h = lgpio.gpiochip_open(4)

#GPIO 18번 핀을 출력으로 설정
BUZZER_PIN = 18
lgpio.gpio_claim_output(h,BUZZER_PIN)

try:
    for i in range(5):
        lgpio.gpio_write(h,BUZZER_PIN,1) # 부저 on
        time.sleep(0.5)
        lgpio.gpio_write(h,BUZZER_PIN,0) #부저 off
        time.sleep(0.5)
finally:
    lgpio.gpio_write(h,BUZZER_PIN,0)
    lgpio.gpiochip_close(h)