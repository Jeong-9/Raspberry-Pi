# import lgpio
# import time

# # GPIO 칩 열기
# h = lgpio.gpiochip_open(0)
# # GPIO 핀번호(BCM 방식)

# SERVO_PIN = 12
# lgpio.gpio_claim_output(h, SERVO_PIN)
# # PWM 주파수(Hz)
# FREQUENCY = 50
# # 각도를펄스폭(마이크로초) 으로변환
# def angle_to_pulse_width(angle):
# # 0도= 1000us, 180도= 2000us
#     pulse_width = 1000 + (angle * 1000 / 180)
#     return int(pulse_width)

# # 서보 모터를 특정 각도로 이동
# def set_servo_angle(angle):
#     pulse_width = angle_to_pulse_width(angle)
# # 소프트웨어 PWM 시작
#     lgpio.tx_pwm(h, SERVO_PIN, FREQUENCY, 
#              pulse_width / 20000 * 100)
#     time.sleep(0.5)

#     # 메인코드
# try:
#     print("서보모터 테스트시작")
#     # 0도로이동
#     print("0도로 이동")
#     set_servo_angle(0)
#     time.sleep(1)

# # 90도로이동
#     print("90도로 이동")
#     set_servo_angle(90)
#     time.sleep(1)
# # 180도로이동
#     print("180도로 이동")
#     set_servo_angle(180)
#     time.sleep(1)

# # PWM 정지
#     lgpio.tx_pwm(h, SERVO_PIN, 1000, 0)
# except KeyboardInterrupt:
#     print("\n프로그램 종료")
# finally:
#     lgpio.gpio_write(h, SERVO_PIN, 0)
#     lgpio.gpiochip_close(h)
#     print("GPIO 리소스 정리 완료")

# import lgpio
# import time

# # GPIO 칩 열기 (라즈베리파이 5는 gpiochip4)
# h = lgpio.gpiochip_open(0)

# # GPIO 핀 번호
# SERVO_PIN = 12
# lgpio.gpio_claim_output(h, SERVO_PIN)
# mode = lgpio.gpio_get_mode(h, SERVO_PIN)
# print("현재 모드:", mode)
# if mode & 2:# 1 입력모드 2 출력모드
#     print("출력 모드 맞음")

# # PWM 주파수 (Hz)
# FREQUENCY = 50

# # 각도를 펄스 폭(마이크로초)으로 변환
# def angle_to_pulse_width(angle):
#     # 0도 = 1000us, 180도 = 2000us
#     pulse_width = 1000 + (angle * 1000 / 180)
#     return int(pulse_width)

# # 서보모터를 특정 각도로 이동
# def set_servo_angle(angle):
#     pulse_width = angle_to_pulse_width(angle)
# # 소프트웨어 PWM 시작
#     lgpio.tx_pwm(h, SERVO_PIN, FREQUENCY,
#                  pulse_width / 20000 * 100)
#     time.sleep(0.5)

# # 메인 코드
# try:
#     print("서보모터 테스트 시작")

# # 0도로 이동
#     print("0도로 이동")
#     set_servo_angle(0)
#     time.sleep(1)

# # 90도로 이동
#     print("90도로 이동")
#     set_servo_angle(90)
#     time.sleep(1)

# # 180도로 이동
#     print("180도로 이동")
#     set_servo_angle(180)
#     time.sleep(1)

# # PWM 정지
#     lgpio.tx_pwm(h, SERVO_PIN, 1000, 0)

# except KeyboardInterrupt:
#     print("\n프로그램 종료")

# finally:
#     lgpio.gpio_write(h, SERVO_PIN, 0)
#     lgpio.gpiochip_close(h)
#     print("GPIO 리소스 정리 완료")


