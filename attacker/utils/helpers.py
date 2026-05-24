import random
import time


def evasion_delay(mode: str) -> None:
    if mode == "stealth":
        time.sleep(random.uniform(0.5, 2.0))
    else:
        time.sleep(random.uniform(0.1, 0.3))
