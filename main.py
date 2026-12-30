"""makefun-keys-excuse: the keys' one-sentence excuse for locking themselves in.

The program writes exactly one sentence -- the excuse the keys themselves make
for locking themselves inside and leaving you at the door -- to a file named
entry.txt inside $MAKEFUN_OUTPUT_DIR (default /output). It uses only the
standard library, touches no network, reads no input and writes nothing else.
"""

import os


SENTENCE = "We're eloping with the deadbolt on a school night, so we've locked ourselves in; sorry about the porch."


def main() -> None:
    output_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
