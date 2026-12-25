"""Simulated unloading station: its robot puts a finished vial into the nest."""

import os
import time
from services.stations.simple_station import run_simple_station


BASE_TOPIC = "NN/Nybrovej/InnoLab/Unloading"
UNLOAD_DURATION = float(os.getenv("UNLOAD_DURATION", "2.0"))


def unload_process(duration=UNLOAD_DURATION):
    time.sleep(duration)


def main():
    run_simple_station(
        base_topic=BASE_TOPIC,
        station_name="Unload",
        command_label="Unloading",
        resource="UnloadingModule",
        process_function=unload_process,
    )


if __name__ == "__main__":
    main()
