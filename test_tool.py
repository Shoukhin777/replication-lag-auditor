# Created and owned by Shoukhin.
import unittest
from tool import audit
def data(source=100,source_time=990,replicas=None):
    return dict(now=1000,max_age=60,max_lag=20,source=dict(sequence=source,observed_at=source_time),replicas=[] if replicas is None else replicas)
def r(name,seq,time):return dict(id=name,sequence=seq,observed_at=time)
class Tests(unittest.TestCase):
    def test_healthy_boundary(self):
        x=audit(data(replicas=[r("a",80,940)]))
        self.assertEqual(x["healthy_count"],1)
        self.assertEqual(x["replicas"][0]["checkpoint_delta"],20)
    def test_multiple_issues(self):
        x=audit(data(replicas=[r("a",70,939)]))
        self.assertEqual(x["replicas"][0]["issues"],["stale_replica","lag_exceeded"])
    def test_stale_source(self):
        x=audit(data(source_time=939,replicas=[r("a",100,1000)]))
        self.assertFalse(x["source_fresh"])
        self.assertEqual(x["replicas"][0]["issues"],["stale_source"])
    def test_ahead(self):
        x=audit(data(replicas=[r("a",101,1000)]))
        self.assertEqual(x["replicas"][0]["issues"],["ahead_of_source"])
    def test_empty(self):
        self.assertEqual(audit(data())["replicas"],[])
    def test_order(self):
        x=data(replicas=[r("b",100,995),r("a",90,996)])
        y=data(replicas=x["replicas"][::-1])
        self.assertEqual(audit(x),audit(y))
    def test_invalid_observations(self):
        for sample in (r("a",True,990),r("a",-1,990),r("a",100,1001),r("",100,990),r("a",2**63,990)):
            with self.assertRaises(ValueError):audit(data(replicas=[sample]))
    def test_duplicate(self):
        with self.assertRaises(ValueError):audit(data(replicas=[r("a",100,990),r("a",90,980)]))
    def test_invalid_source(self):
        for sample in (data(source_time=1001),data(source=-1),{**data(),"max_lag":False},None):
            with self.assertRaises(ValueError):audit(sample)
