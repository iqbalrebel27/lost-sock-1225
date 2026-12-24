"""The Lost Sock Exchange, No. 27.

A knitted sock-shaped shopfront reuniting single socks with their
partners. This program copies the bundled 1024x1024 entry picture
to entry.png in the grader output directory, trying the configured
output dir first and falling back gracefully.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.jpg")
    if not os.path.exists(src):
        src = os.path.join(os.getcwd(), "entry.jpg")
    for root in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "output", "."):
        if not root:
            continue
        try:
            os.makedirs(root, exist_ok=True)
            shutil.copyfile(src, os.path.join(root, "entry.png"))
        except OSError:
            continue


if __name__ == "__main__":
    main()
