import argparse
import time

import qwiic_buzzer
from lib import common, log

NAME = 'beacon'
SLEEP_TIME = 10  # 10 seconds

try:
    with open('.version', 'r', encoding='UTF-8') as f:
        VERSION = f.read().strip()
except FileNotFoundError as err:
    log.error(err, exit_code=3)

parser = argparse.ArgumentParser(prog=NAME)
parser.add_argument('--version',
                    action='version',
                    version=f'{NAME} v{VERSION} ({common.python_version()})',
                    help='show version and exit')

parser.parse_args()

log.info(f'{NAME} v{VERSION} ({common.python_version()})')
log.info(f'beaconing every {SLEEP_TIME} seconds')

def init_qwiic_buzzer():
    buzzer = qwiic_buzzer.QwiicBuzzer(address=0x34)

    if not buzzer.begin():
        log.error('qwiic buzzer device not found', exit_code=3)

    return buzzer

def startup_jingle(buzzer):
    # Frequency (Hz), duration (ms), pause (ms)
    notes = [
        (1047, 85, 35),   # C6
        (1319, 85, 35),   # E6
        (1568, 150, 90),  # G6

        (1568, 75, 35),   # G6, countdown pulse
        (1568, 75, 35),   # G6, countdown pulse

        (1760, 115, 35),  # A6
        (1976, 125, 25),  # B6
        (2093, 500, 0),   # C7, liftoff
    ]

    for frequency, duration, pause in notes:
        buzzer.configure(
            frequency=frequency,
            duration=duration,
            volume=4,
        )

        buzzer.on()
        time.sleep((duration + pause) / 1000)
        buzzer.off()

def beacon_loop(buzzer):
    buzzer.configure(
        frequency=2730,
        duration=100,
        volume=4
    )

    while True:
        started = time.monotonic()

        buzzer.on()
        time.sleep(0.10)
        buzzer.off()

        time.sleep(0.15)

        buzzer.on()
        time.sleep(0.10)
        buzzer.off()

        elapsed = time.monotonic() - started
        time.sleep(max(0, SLEEP_TIME - elapsed))

buzzer = init_qwiic_buzzer()
startup_jingle(buzzer)
beacon_loop(buzzer)
