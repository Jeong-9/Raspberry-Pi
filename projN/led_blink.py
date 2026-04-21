import time
import lgpio

LED_GPIO = 18  # 우리가 위에서 고른 GPIO번호

#1) 라즈베리파이GPIO 칩 열기
h = lgpio.gpiochip_open(0)

#2) 우리가 쓸 핀을 출력모드로 설정
lgpio.gpio_claim_output(h,LED_GPIO)

try:
    while True:
        #3) LED켜기
        lgpio.gpio_write(h,LED_GPIO,1)
        print("LED ON")
        time.sleep(1)

        #4)LED끄기
        lgpio.gpio_write(h,LED_GPIO,0)
        print("LED OFF")
        time.sleep(1)
except KeyboardInterrupt:
    print("프로그램 종료")
finally:
    lgpio.gpiochip_close(h)