import lgpio
import time

CHIP = 0
LED_PIN = 18  # PWM 가능핀
#(GPIO18은 대부분의 보드에서 PWM 하드웨어 채널 연결)

#GPIO 초기화
h = lgpio.gpiochip_open(CHIP)
lgpio.gpio_claim_output(h,LED_PIN)

print("LED 밝기 조절 테스트 시작(Ctrl + C로 종료)")

try:
    while True:
        # 밝기 점점 증가
        for duty in range(0,101,5):  # 0% ~ 100%
            lgpio.tx_pwm(h, LED_PIN, 500, duty)  # 500Hz, duty%
            time.sleep(0.05)
            # 밝기점점감소
        for duty in range(100, 1, -5):
            lgpio.tx_pwm(h, LED_PIN, 500, duty)
            time.sleep(0.05)
except KeyboardInterrupt:
    print("종료합니다.")
finally:
    lgpio.gpio_write(h, LED_PIN, 0)
    lgpio.gpiochip_close(h)


