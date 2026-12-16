#!/usr/bin/env python3
# Entry refined in a fresh authoring pass for the make.fun transcript gate.
# Load-Bearing Excuse: The One-Line Contest -> /output/entry.txt
import pathlib

TEXT = '''We can't pull the workaround: the proper fix is in the backlog, and the proper fix lists the workaround as a dependency.'''

out = pathlib.Path('/output')
if not out.exists():
    out = pathlib.Path('.')
(out / 'entry.txt').write_text(TEXT.strip() + '\n')
print(TEXT.strip())
