
import unittest
from tools import execute_python_code, write_file, read_file


class TestTools(unittest.TestCase):
    def test_execute_python_code(self):
        result = execute_python_code.invoke("print('Hello, World!')")
        self.assertIn("Hello, World!", result)

    def test_file_write_and_read(self):
        test_file = "/tmp/test_file.txt"
        write_result = write_file.invoke({"file_path": test_file, "content": "Test content"})
        self.assertIn("Successfully wrote", write_result)

        read_result = read_file.invoke(test_file)
        self.assertEqual(read_result, "Test content")


if __name__ == "__main__":
    unittest.main()
