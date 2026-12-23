import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from convertor import toon_converter  # noqa: E402


class ListItemIndentationTest(unittest.TestCase):
    def test_later_fields_sit_under_the_first_field(self):
        data = [{"id": 1, "tags": ["a", "b"]}]
        self.assertEqual(
            toon_converter(data),
            "[1]:\n"
            "  - id: 1\n"
            "    tags[2]: a,b",
        )

    def test_nested_object_in_first_field_is_indented_past_it(self):
        data = [{"info": {"name": "Ann"}, "age": 20}]
        self.assertEqual(
            toon_converter(data),
            "[1]:\n"
            "  - info:\n"
            "      name: Ann\n"
            "    age: 20",
        )

    def test_tabular_list_is_unchanged(self):
        data = [{"a": 1, "b": 2}, {"a": 3, "b": 4}]
        self.assertEqual(toon_converter(data), "[2]{a,b}:\n  1,2\n  3,4")


if __name__ == "__main__":
    unittest.main()
