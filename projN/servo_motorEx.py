import lgpio
import time

h = lgpio.gpiochip_open(0)
SERVO_PIN = 12
FREQUENCY = 50
lgpio.gpio_claim_output(h, SERVO_PIN)
current_angle = 90  # 현재 각도 추적

def set_angle(angle):
    """즉시 각도 설정"""
    pw = 1000 + (angle * 1000 / 180)
    lgpio.tx_pwm(h, SERVO_PIN, FREQUENCY, pw / 20000 * 100)

def smooth_move(target_angle, speed=5):
    """
    현재 각도에서 목표 각도까지 부드럽게 이동
    speed: 한 번에 이동할 각도 (작을수록 부드러움)
    """
    global current_angle
    
    if target_angle > current_angle:
        step = speed
        angles = range(current_angle, target_angle + 1, step)
    else:
        step = -speed
        angles = range(current_angle, target_angle - 1, step)
    
    for angle in angles:
        set_angle(angle)
        time.sleep(0.1)  # 20ms 딜레이
    
    set_angle(target_angle)
    current_angle = target_angle
try:
    print("부드러운 서보모터 제어")
    
    # 초기 위치
    set_angle(90)
    current_angle = 90
    time.sleep(1)
    
    # 부드럽게 이동
    print("0도로 부드럽게 이동")
    smooth_move(0, speed=2)
    time.sleep(1)
    
    print("180도로 부드럽게 이동")
    smooth_move(180, speed=3)
    time.sleep(1)
    
    print("90도로 복귀")
    smooth_move(90, speed=5)
    
finally:
    lgpio.tx_pwm(h, SERVO_PIN, 1000, 0)
    lgpio.gpio_write(h, SERVO_PIN, 0)
    lgpio.gpiochip_close(h)