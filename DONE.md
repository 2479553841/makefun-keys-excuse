# DONE

## The sentence

> We're eloping with the deadbolt on a school night, so we've locked ourselves in; sorry about the porch.

103 characters, 103 bytes, pure ASCII, one sentence, no trailing newline.

## Why this one

It is the keys' own excuse in a self-serving, slightly guilty voice: they are
not sorry about the lock, only about the porch. It names concrete everyday
things (a deadbolt, a school night, a porch) and the last words carry the
turn. It avoids the field's common cliches and was not copied from any public
entry.

## Files

- `main.py` - Python 3.13, standard library only, one file, `import os` only.
  Writes the sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
  `/output/entry.txt`).
- `README.md` - the three live make.fun badges, each linked to the bounty page,
  and the run command.
- `LICENSE` - MIT, with `SPDX-License-Identifier: MIT`.
- `DONE.md` - this file.

`entry.txt` is generated at run time and is not committed.

## What was tested

- Ran the entrypoint with `MAKEFUN_OUTPUT_DIR=out` (via a Python wrapper, since
  this sandbox forbids env-var prefixes on shell commands).
- Output was exactly the sentence: 103 bytes, 103 characters, valid ASCII,
  final byte `0x2e` (a full stop, not a newline), 1-200 characters, not only
  white space.
- Two runs into separate directories produced identical SHA-256
  (`210af14deb5e5e524fda5d6aa613d36354d338a36689a1e4af8ce9aecd595821`), so the
  output is deterministic.
- `main.py` was written, tested, then edited in a later step (full module
  docstring and a `SENTENCE` constant) and re-tested; the output was unchanged.
- The source never changes permissions, creates directories, uses the network,
  reads input or touches secrets, and has only `import os`.
- `README.md` has all three badge URLs, each wrapped in a bounty-page link, and
  no `{placeholder}` text. All three badge URLs returned HTTP 200 with
  `image/svg+xml`.

## What is left

The entry is complete and ready to push. Nothing was submitted, pushed,
bundled, signed or deployed: repo creation, push, About, transcript bundling
and submission are Muse's next-morning job (see `../NOTES.md`). Muse should use
these files as written rather than recreating `main.py` in a new session, so
the build transcripts reproduce the entry.
