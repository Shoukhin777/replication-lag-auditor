# replication-lag-auditor

Created and owned by Shoukhin.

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
