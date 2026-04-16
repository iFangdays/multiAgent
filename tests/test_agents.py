
import unittest
from agents import CodeWriter, TestEngineer, UIDesigner


class TestAgents(unittest.TestCase):
    def test_code_writer_initialization(self):
        agent = CodeWriter()
        self.assertEqual(agent.name, "CodeWriter")
        self.assertEqual(agent.role, "编程工程师")

    def test_test_engineer_initialization(self):
        agent = TestEngineer()
        self.assertEqual(agent.name, "TestEngineer")
        self.assertEqual(agent.role, "测试工程师")

    def test_ui_designer_initialization(self):
        agent = UIDesigner()
        self.assertEqual(agent.name, "UIDesigner")
        self.assertEqual(agent.role, "UI设计师")


if __name__ == "__main__":
    unittest.main()
