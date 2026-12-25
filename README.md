# station-simulator

Simulated PackML stations for AASPIRE lines: each runs the PackML state machine of a station, takes its commands and
reports its state over MQTT or OPC UA as the station's AAS describes it (its Asset Interfaces Description), queues the
units it serves (Occupy, Release) and registers its AAS on start. The AASs are aas-model's (`resource_instances`);
`resources/` holds their exports.

| Where | What |
| --- | --- |
| `packml_runtime/` | The PackML state machine, MQTT proxy, OPC UA server and AAS client the stations share |
| `services/stations/` | One service per station: loading, inspection (camera), unloading, rejecting; stoppering and capping are not started by the compose file any more, their FORTE programs are simulated instead (aseptic-line `cell/sim`). The table and its shuttles are planar-controller's |
| `resources/` | The stations' Resource exports, regenerated from aas-model (`resources/export.py`) |
| `deployment/` | The images and the compose file of the simulated stations |

```bash
PYTHONPATH=../aas-model/src python resources/export.py         # the Resources from aas-model beside this repository
docker compose -f deployment/compose/stations-compose.yml up -d   # --profile camera for the inspection station
```

In a line's stack they are included by deploy (`aas.py up --stations`) and join its network; the broker is
`mosquitto` there, as the stations' AASs name it.

`deployment/docker/PlanarTable.dockerfile` builds the Planar Motors simulator under Wine; it needs its installers
(`Simulation Installer.msi`, `setup.exe`) in `deployment/docker/`, which are not in this repository.

Moved from AP2030-UNS (`simulated_stations/` and `packml_runtime/`, with their history) on 26 Nov 2026. The
stations' MQTT schemas are aas-model's `MQTTSchemas` submodule (AAU-AASPIRE/mqtt_schemas). Part of
[AASPIRE](https://github.com/AAU-AASPIRE/aaspire).
