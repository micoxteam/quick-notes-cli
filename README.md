# quick-notes-cli

A lightweight Python CLI tool for creating, listing, searching, and deleting local plain-text and Markdown notes. It uses only the Python standard library with no external dependencies.

## Features

- Create timestamped Markdown notes with a title and optional body
- List saved notes in reverse chronological order
- Case-insensitive keyword search across filenames and note content
- Delete notes safely (rejects path traversal outside the notes directory)

## Requirements

- Python 3.9+

## Usage

By default, notes are stored in `~/.quick-notes`. Pass `--dir` to use a different directory.

```bash
# Add a note
python3 notes.py add "Meeting Notes" "Discuss release timeline and testing plan."

# List notes
python3 notes.py list

# Search notes
python3 notes.py search "timeline"

# Delete a note
python3 notes.py delete 20261228-233000-meeting-notes.md

# Use a custom directory
python3 notes.py --dir ./my-notes list
```

## Running Tests

```bash
python3 -m unittest discover -v
```

## License

MIT — see [LICENSE](LICENSE).
