import lgpio
import time

# -----------------------------
# GPIO 설정
# -----------------------------
h = lgpio.gpiochip_open(0)

BUZZER_PIN = 17   # 부저
LED_PIN = 18      # LED
TRIG_PIN = 23     # 초음파 TRIG
ECHO_PIN = 24     # 초음파 ECHO

lgpio.gpio_claim_output(h, BUZZER_PIN)
lgpio.gpio_claim_output(h, LED_PIN)
lgpio.gpio_claim_output(h, TRIG_PIN)
lgpio.gpio_claim_input(h, ECHO_PIN)

lgpio.gpio_write(h, BUZZER_PIN, 0)
lgpio.gpio_write(h, LED_PIN, 0)
lgpio.gpio_write(h, TRIG_PIN, 0)

# -----------------------------
# 음계
# -----------------------------
notes = {
    'B3': 247, 'C4': 262, 'D4': 294, 'D#4': 311, 'E4': 330, 'F4': 349, 'F#4': 370, 'G4': 392, 'A4': 440, 'A#4': 466, 'B4': 494,
    'C5': 523, 'C#5': 554, 'D5': 587, 'D#5': 622, 'E5': 659, 'F5': 698, 'F#5': 740, 'G5': 784, 'G#5': 831, 'A5': 880, 'A#5': 932, 'B5': 988,
    'C6': 1047, 'D6': 1175, 'R': 0
}

# -----------------------------
# 멜로디 데이터
# -----------------------------
mario_melody = [
    ('E5', 0.12), ('E5', 0.12), ('R', 0.12), ('E5', 0.12),
    ('R', 0.12), ('C5', 0.12), ('E5', 0.12), ('R', 0.12),
    ('G5', 0.18), ('R', 0.18), ('G4', 0.18), ('R', 0.18)
]

hogwarts_melody = [
    ('B4', 0.2), ('E5', 0.3), ('G5', 0.1), ('F#5', 0.2), 
    ('E5', 0.4), ('B5', 0.2), ('A5', 0.6), 
    ('F#5', 0.4), ('E5', 0.3), ('G5', 0.1), ('F#5', 0.2), 
    ('D#5', 0.4), ('F5', 0.2), ('B4', 0.6)
]

# -----------------------------
# 부저 및 LED 제어 함수
# -----------------------------
def play_tone_with_led(frequency, duration, led_mode):
    """
    led_mode: 
    - 0: OFF
    - 1: 일정한 간격 (마리오: 음이 나올 때 켜짐)
    - 2: 매우 빠르게 깜박임 (호그와트: 음 지속시간 동안 고속 점멸)
    """
    if frequency > 0:
        lgpio.tx_pwm(h, BUZZER_PIN, frequency, 50)
        
        if led_mode == 1: # 마리오: 음 길이에 맞춰 켬
            lgpio.gpio_write(h, LED_PIN, 1)
            time.sleep(duration)
        elif led_mode == 2: # 호그와트: 고속 점멸 (0.05초 간격)
            elapsed = 0
            while elapsed < duration:
                lgpio.gpio_write(h, LED_PIN, 1)
                time.sleep(0.04)
                lgpio.gpio_write(h, LED_PIN, 0)
                time.sleep(0.04)
                elapsed += 0.08
        
        lgpio.tx_pwm(h, BUZZER_PIN, 0, 0)
        lgpio.gpio_write(h, LED_PIN, 0)
    else:
        lgpio.gpio_write(h, LED_PIN, 0)
        time.sleep(duration)

def play_melody(melody_type):
    if melody_type == "mario":
        for note, duration in mario_melody:
            play_tone_with_led(notes[note], duration, 1)
            time.sleep(0.02)
    elif melody_type == "hogwarts":
        for note, duration in hogwarts_melody:
            play_tone_with_led(notes[note], duration, 2)
            time.sleep(0.02)

# -----------------------------
# 초음파 거리 측정 함수
# -----------------------------
def get_distance():
    lgpio.gpio_write(h, TRIG_PIN, 0)
    time.sleep(0.0002)
    lgpio.gpio_write(h, TRIG_PIN, 1)
    time.sleep(0.00001)
    lgpio.gpio_write(h, TRIG_PIN, 0)

    start_timeout = time.time() + 0.04
    pulse_start = time.time()
    while lgpio.gpio_read(h, ECHO_PIN) == 0:
        pulse_start = time.time()
        if pulse_start > start_timeout: return None

    end_timeout = time.time() + 0.04
    pulse_end = time.time()
    while lgpio.gpio_read(h, ECHO_PIN) == 1:
        pulse_end = time.time()
        if pulse_end > end_timeout: return None

    pulse_duration = pulse_end - pulse_start
    distance = pulse_duration * 34300 / 2
    return round(distance, 2)

# -----------------------------
# 메인 루프
# -----------------------------
try:
    print("시스템 가동 중...")
    while True:
        distance = get_distance()
        if distance is None:
            time.sleep(0.1)
            continue

        if distance <= 5:
            print(f"[{distance}cm] 호그와트 테마 - 고속 점멸!")
            play_melody("hogwarts")
        elif distance <= 10:
            print(f"[{distance}cm] 마리오 테마 - 일반 깜박임")
            play_melody("mario")
        else:
            lgpio.gpio_write(h, LED_PIN, 0)
            lgpio.tx_pwm(h, BUZZER_PIN, 1000, 0)
            time.sleep(0.1)

except KeyboardInterrupt:
    print("\n사용자에 의해 종료되었습니다.")

finally:
    lgpio.tx_pwm(h, BUZZER_PIN, 1000, 0)
    lgpio.gpio_write(h, LED_PIN, 0)
    lgpio.gpio_write(h, TRIG_PIN, 0)
    lgpio.gpiochip_close(h)