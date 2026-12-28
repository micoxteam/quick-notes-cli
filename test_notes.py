import tempfile
import unittest
from pathlib import Path

import notes


class NotesCliTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.notes_dir = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_add_and_list(self) -> None:
        created = notes.add_note(self.notes_dir, "Daily Plan", "Finish docs")
        self.assertTrue(created.exists())
        self.assertIn("# Daily Plan", created.read_text(encoding="utf-8"))
        listed = notes.list_notes(self.notes_dir)
        self.assertEqual([p.name for p in listed], [created.name])

    def test_search(self) -> None:
        notes.add_note(self.notes_dir, "Groceries", "Milk and coffee")
        notes.add_note(self.notes_dir, "Reading", "Python cookbook")
        matches = notes.search_notes(self.notes_dir, "coffee")
        self.assertEqual(len(matches), 1)
        self.assertIn("groceries", matches[0].name)

    def test_delete_blocks_traversal(self) -> None:
        self.assertFalse(notes.delete_note(self.notes_dir, "../outside.md"))

    def test_delete_existing(self) -> None:
        created = notes.add_note(self.notes_dir, "Temp", "remove me")
        self.assertTrue(notes.delete_note(self.notes_dir, created.name))
        self.assertFalse(created.exists())


if __name__ == "__main__":
    unittest.main()
