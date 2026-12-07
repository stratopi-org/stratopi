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
buzzer = None

def init_qwiic_buzzer():
    buzzer = qwiic_buzzer.QwiicBuzzer(address=0x34)

    if not buzzer.begin():
        log.error('qwiic buzzer device not found', exit_code=3)

    return buzzer

def startup_jingle():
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
            volume=4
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
