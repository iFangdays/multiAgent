
import unittest
from coordination.orchestrator import Orchestrator


class TestOrchestrator(unittest.TestCase):
    def setUp(self):
        self.orchestrator = Orchestrator()

    def test_route_code_task(self):
        task = "Write a Python function to add two numbers"
        agent_key = self.orchestrator.route_task(task)
        self.assertEqual(agent_key, "code_writer")

    def test_route_test_task(self):
        task = "Write tests for this function"
        agent_key = self.orchestrator.route_task(task)
        self.assertEqual(agent_key, "test_engineer")

    def test_route_ui_task(self):
        task = "Design a landing page with HTML and CSS"
        agent_key = self.orchestrator.route_task(task)
        self.assertEqual(agent_key, "ui_designer")


if __name__ == "__main__":
    unittest.main()
