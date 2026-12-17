"""Deliver the apology note left after deleting production.

One fixed sentence does all the work: it owns the mistake in
plain words, apologises with no blame shifted anywhere, and
offers to make it right — rebuilding the database row by row,
apologising to each table by name on the way. The courtesy is
tiny; the disaster is not. That gap is the joke.

The writer validates the gate (UTF-8, one line, 1-200
characters), clears only the contents of the output folder,
stages the file inside that folder, and moves it into place
with mode 0644. Standard library only; no network.
"""

import os
import shutil
import sys

MESSAGE = (
    "Please forgive me — I deleted the production database, "
    "entirely my fault. May I rebuild it row by row, apologising "
    "to each table by name as I go?"
)

GATE = {"min_chars": 1, "max_chars": 200}


class ApologyWriter:
    """Validate and publish the apology into a destination folder."""

    def __init__(self, folder, text=MESSAGE):
        self.folder = folder
        self.text = text

    def check_gate(self):
        if not self.text.strip():
            raise ValueError("message is blank")
        if "\n" in self.text or "\r" in self.text:
            raise ValueError("message must be one line")
        if not GATE["min_chars"] <= len(self.text) <= GATE["max_chars"]:
            raise ValueError("message must be 1 to 200 characters")
        self.text.encode("utf-8")

    def clear_folder(self):
        os.makedirs(self.folder, exist_ok=True)
        for entry in os.scandir(self.folder):
            if entry.is_dir(follow_symlinks=False):
                shutil.rmtree(entry.path)
            else:
                os.unlink(entry.path)

    def publish(self):
        self.check_gate()
        self.clear_folder()
        staging = os.path.join(self.folder, ".apology-staging.tmp")
        destination = os.path.join(self.folder, "entry.txt")
        payload = (self.text + "\n").encode("utf-8")
        with open(staging, "wb") as handle:
            handle.write(payload)
        os.chmod(staging, 0o644)
        os.replace(staging, destination)
        os.chmod(destination, 0o644)


def main(argv):
    folder = argv[1] if len(argv) > 1 else "/output"
    ApologyWriter(folder).publish()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
