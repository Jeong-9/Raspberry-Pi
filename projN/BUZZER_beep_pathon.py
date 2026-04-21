import lgpio
import time

h = lgpio.gpiochip_open(0)
BUZZER_PIN = 18
lgpio.gpio_claim_output(h, BUZZER_PIN)

# 더 폭넓은 음역대
notes = {
    'C4': 262, 'C#4': 277, 'D4': 294, 'D#4': 311, 'E4': 330, 'F4': 349, 'F#4': 370, 'G4': 392, 'G#4': 415, 'A4': 440, 'A#4': 466, 'B4': 494,
    'C5': 523, 'C#5': 554, 'D5': 587, 'D#5': 622, 'E5': 659, 'F5': 698, 'F#5': 740, 'G5': 784, 'G#5': 831, 'A5': 880, 'A#5': 932, 'B5': 988,
    'C6': 1047, 'R': 0
}

def play_tone(frequency, duration):
    if frequency > 0:
        lgpio.tx_pwm(h, BUZZER_PIN, frequency, 50)
        time.sleep(duration)
        lgpio.tx_pwm(h, BUZZER_PIN, 0, 0)
    else:
        time.sleep(duration)

# 엇박자가 강조된 요네즈 켄시 특유의 몰아치는 리듬
melody = [
    # 도입부: 낮게 깔리다가 확 올라가는 느낌
    ('C4', 0.1), ('C#4', 0.1), ('D4', 0.1), ('D#4', 0.1), 
    ('G#4', 0.15), ('G#4', 0.15), ('R', 0.05), ('G#4', 0.1), ('F#4', 0.2),

    # 전개: 빠르게 쏘아붙이는 리듬
    ('C5', 0.1), ('C5', 0.1), ('A#4', 0.1), ('G#4', 0.1), ('A#4', 0.1), ('C5', 0.1),
    ('D#5', 0.2), ('C#5', 0.1), ('C5', 0.1), ('A#4', 0.3),

    # 하이라이트: "아이리스 아웃!" 연출처럼 터지는 구간
    ('G#5', 0.12), ('G#5', 0.12), ('F#5', 0.12), ('G#5', 0.12), 
    ('A#5', 0.15), ('G#5', 0.15), ('C6', 0.4), ('R', 0.1),
    
    # 마무리: 여운을 남기며 하행
    ('G#5', 0.15), ('F#5', 0.15), ('D#5', 0.15), ('C#5', 0.15), ('C5', 0.5)
]

try:
    print("Playing: Yonezu Kenshi Style (High Energy)")
    for note, duration in melody:
        play_tone(notes.get(note, 0), duration)
        time.sleep(0.02) # 음 분리
finally:
    lgpio.tx_pwm(h, BUZZER_PIN, 1000, 0)
    lgpio.gpio_write(h, BUZZER_PIN, 0)
    lgpio.gpiochip_close(h)