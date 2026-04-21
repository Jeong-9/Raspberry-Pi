import lgpio
import time

CHIP = 0
TRIG = 23
ECHO = 24

h = lgpio.gpiochip_open(CHIP)
lgpio.gpio_claim_output(h, TRIG)
lgpio.gpio_claim_input(h, ECHO)

print("HC-SR04 초음파 센서 테스트 시작")

try:
    while True:
        # 1) TRIG 초기화
        lgpio.gpio_write(h, TRIG, 0)
        time.sleep(0.000002)

        # 2) 10us 펄스 발생
        lgpio.gpio_write(h, TRIG, 1)
        time.sleep(0.00001)
        lgpio.gpio_write(h, TRIG, 0)

        # 3) Echo 시작 대기 (timeout 포함)
        timeout = time.perf_counter() + 0.02
        while lgpio.gpio_read(h, ECHO) == 0:
            start = time.perf_counter()
            if start > timeout:
                print("Echo HIGH 대기 timeout")
                start = None
                break

        if start is None:
            time.sleep(1)
            continue

        # 4) Echo 끝 대기 (timeout 포함)
        timeout = time.perf_counter() + 0.02
        stop = start
        while lgpio.gpio_read(h, ECHO) == 1:
            stop = time.perf_counter()
            if stop > timeout:
                print("Echo LOW 대기 timeout")
                stop = None
                break

        if stop is None:
            time.sleep(1)
            continue

        # 5) 거리 계산
        elapsed = stop - start
        distance = (elapsed * 34300) / 2 #약 343 m/s (섭씨 20도 기준)

        print("거리: %.2f cm" % distance)
        time.sleep(1)

except KeyboardInterrupt:
    print("종료 중...")

finally:
    lgpio.gpio_write(h, TRIG, 0)
    lgpio.gpiochip_close(h)