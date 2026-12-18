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
