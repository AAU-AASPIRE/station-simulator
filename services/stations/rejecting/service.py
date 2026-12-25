"""Simulated rejecting station: its robot drops a failed vial into the bin."""

import os
import time
from services.stations.simple_station import run_simple_station


BASE_TOPIC = "NN/Nybrovej/InnoLab/Rejecting"
REJECT_DURATION = float(os.getenv("REJECT_DURATION", "1.5"))


def reject_process(duration=REJECT_DURATION):
    time.sleep(duration)


def main():
    run_simple_station(
        base_topic=BASE_TOPIC,
        station_name="Rejecting",
        command_label="Rejecting",
        resource="RejectingModule",
        process_function=reject_process,
    )


if __name__ == "__main__":
    main()
