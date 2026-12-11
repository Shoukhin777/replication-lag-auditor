# replication-lag-auditor

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Identify stale or lagging replication checkpoints using timestamped observations from a common ordered stream.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Source and replica sequences, timestamps, age and lag thresholds |
| Output | Replica freshness, checkpoint delta and issue counts |
| Limits | Does not contact storage systems or measure byte/time replication lag. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py input.json
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#Replication #DisasterRecovery #Monitoring #Backup #Python #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


Audit replication freshness and checkpoint lag using normalized offline observations.

Python 3.10+, standard library only. Save this example as input.json and run `python tool.py input.json`.

```json
{
  "now": 1000,
  "max_age": 60,
  "max_lag": 20,
  "source": {
    "sequence": 100,
    "observed_at": 990
  },
  "replicas": [
    {
      "id": "replica-a",
      "sequence": 90,
      "observed_at": 995
    },
    {
      "id": "replica-b",
      "sequence": 70,
      "observed_at": 950
    }
  ]
}
```

All sequence numbers must belong to the same ordered stream and generation. Timestamps are nonnegative integer seconds from a shared epoch. Source freshness and replica freshness are assessed independently. A replica ahead of the observed source is reported as inconsistent, not healthy. Lag is a checkpoint count, not bytes or elapsed replication time. This utility does not access storage systems, initiate replication, or certify recovery-point objectives.

Tests: `python -m unittest -v`.

MIT License. See LICENSE.
