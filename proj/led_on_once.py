import time
import lgpio

LED_GPIO = 18 #우리가 위에서 고름 GPIO 번호

h = lgpio.gpiochip_open(0)

lgpio.gpio_claim_output(h,LED_GPIO)

lgpio.gpio_write(h,LED_GPIO,1)
print("LED ON")
time.sleep(5)

lgpio.gpio_write(h,LED_GPIO,0)
print("LED OFF")

lgpio.gpiochip_close(h)
 


