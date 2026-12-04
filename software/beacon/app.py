import time

import qwiic_buzzer
from lib import log

buzzer = qwiic_buzzer.QwiicBuzzer(address=0x34)

if not buzzer.begin():
    log.error('qwiic buzzer device not found', exit_code=3)


def startup():
    # Frequency (Hz), duration (ms), pause (ms)
    notes = [
        (1047, 100, 50),
        (1319, 100, 50),
        (1568, 350, 100),
        (1319, 100, 50),
        (1047, 150, 50),
        (2093, 400, 0),
    ]

    for frequency, duration, pause in notes:
        buzzer.configure(
            frequency=frequency,
            duration=duration,
            volume=5
        )

        buzzer.on()
        time.sleep((duration + pause) / 1000)


try:
    # Play startup jingle once
    startup()

    # Configure recovery beacon
    buzzer.configure(
        frequency=2730,
        duration=100,
        volume=5
    )

    # Play double-blip beacon every 10 seconds
    while True:
        started = time.monotonic()

        buzzer.on()
        time.sleep(0.25)
        buzzer.on()

        time.sleep(max(0, 10 - (time.monotonic() - started)))

finally:
    buzzer.off()
