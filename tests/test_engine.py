import unittest
from campus_route_optimizer.engine import analyze
from campus_route_optimizer.reporting import render_html


class RouteTests(unittest.TestCase):
    def test_closed(self):
        data={"nodes":["A","B"],"edges":[{"from":"A","to":"B","meters":10,"accessible":True}],"start":"A","end":"B","closed":[["A","B"]]}
        self.assertEqual(analyze(data)["actionable"],1)
    def test_accessible(self):
        data={"nodes":["A","B","C"],"edges":[{"from":"A","to":"B","meters":10,"accessible":False},{"from":"A","to":"C","meters":20,"accessible":True},{"from":"C","to":"B","meters":20,"accessible":True}],"start":"A","end":"B","accessible":True}
        self.assertEqual(analyze(data)["metrics"]["distance_m"],40)

    def setUp(self):
        self.sample = {
            "nodes": ["A", "B", "C", "D"],
            "edges": [
                {"from": "A", "to": "B", "meters": 10, "accessible": True},
                {"from": "B", "to": "D", "meters": 10, "accessible": True},
                {"from": "A", "to": "C", "meters": 15, "accessible": True},
                {"from": "C", "to": "D", "meters": 15, "accessible": True},
            ],
            "start": "A", "end": "D", "accessible": True,
        }

    def test_avoid_nodes_redirects_route(self):
        result = analyze(dict(self.sample, avoid_nodes=["B"]))
        self.assertEqual(result["metrics"]["distance_m"], 30)
        self.assertEqual(result["metrics"]["edges_at_avoided_nodes"], 2)
        self.assertEqual([row["to"] for row in result["rows"]], ["C", "D"])

    def test_no_route_explains_applied_constraints(self):
        result = analyze(dict(self.sample, avoid_nodes=["B"], closed=[["C", "D"]]))
        self.assertFalse(result["metrics"]["reachable"])
        self.assertEqual(result["metrics"]["closed_edges"], 1)
        self.assertEqual(result["metrics"]["reachable_nodes"], 2)

    def test_invalid_avoid_list(self):
        for avoid in ("B", ["missing"], ["A"], ["D"], [True]):
            with self.subTest(avoid=avoid), self.assertRaises(ValueError):
                analyze(dict(self.sample, avoid_nodes=avoid))

    def test_same_endpoint_and_no_exclusions(self):
        result = analyze(dict(self.sample, end="A"))
        self.assertTrue(result["metrics"]["reachable"])
        self.assertEqual(result["metrics"]["distance_m"], 0)
        self.assertEqual(result["rows"], [])
