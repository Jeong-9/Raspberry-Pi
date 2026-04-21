import time
import lgpio

LED_GPIO = 18   # 우리가 위에서 고른 GPIO 번호

# 1) 라즈베리파이 GPIO 칩 열기
h = lgpio.gpiochip_open(0)   # 보통 0번 칩이면 됨

# 2) 우리가 쓸 핀을 출력모드로 설정
lgpio.gpio_claim_output(h, LED_GPIO)
# 3) LED 켜기 (GPIO High)
lgpio.gpio_write(h, LED_GPIO, 1)
print("LED ON")
time.sleep(5)

# 4) LED 끄기
lgpio.gpio_write(h, LED_GPIO, 0)
print("LED OFF")

# 5) 마무리
lgpio.gpiochip_close(h)