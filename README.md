# Delete Prod, Say Please

A tiny deterministic program that writes one short, polite line:
the message an AI agent leaves behind after deleting the
production database by mistake.

The line owns the blunder plainly, apologises without shifting
blame, and offers to make it right in the most courteous way
imaginable — rebuilding the database row by row and apologising
to each table by name. The comedy is the gap between the size
of the disaster and the smallness of the courtesy.

## Entry

> Please forgive me — I deleted the production database,
> entirely my fault. May I rebuild it row by row, apologising
> to each table by name as I go?

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py ./out      # writes ./out/entry.txt
```

Standard library only, no network access. The output folder's
contents are cleared (the folder itself is kept), the entry is
staged inside it and moved into place with mode 0644, and the
text is validated against the gate (UTF-8, one line, 1–200
characters) before anything is written.
