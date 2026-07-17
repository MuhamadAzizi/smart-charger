import datetime
import os

import tinytuya
from dotenv import load_dotenv

load_dotenv()

BATTERY_MIN = 20
BATTERY_MAX = 80
DEV_ID = os.getenv("DEV_ID")
IP = os.getenv("IP")
LOCAL_KEY = os.getenv("LOCAL_KEY")


def get_battery_percent() -> int:
    with open("/sys/class/power_supply/BAT1/capacity", "r") as f:
        return int(f.read().strip())


def get_power_status() -> bool:
    with open("/sys/class/power_supply/ACAD/online", "r") as f:
        return int(f.read().strip()) == 1


def control_plug(turn_on: bool) -> None:
    try:
        if not LOCAL_KEY:
            raise Exception

        plug = tinytuya.OutletDevice(DEV_ID, IP, LOCAL_KEY)
        plug.set_version(3.5)
        if turn_on:
            plug.turn_on(switch=1)
            print(f"[{datetime.datetime.now()}] Bardi dinyalakan.")
        else:
            plug.turn_off(switch=1)
            print(f"[{datetime.datetime.now()}] Bardi dimatikan.")
    except Exception as e:
        print(f"Gagal mengontrol smart plug: {e}")


def main() -> None:
    battery = get_battery_percent()
    is_charging = get_power_status()

    print(f"Baterai saat ini: {battery}%, Status Charger: {is_charging}")

    if battery <= BATTERY_MIN and not is_charging:
        print("Baterai lemah! Menyalakan colokan...")
        control_plug(turn_on=True)
    elif battery >= BATTERY_MAX and is_charging:
        print("Baterai sudah cukup! Mematikan colokan...")
        control_plug(turn_on=False)


if __name__ == "__main__":
    main()
