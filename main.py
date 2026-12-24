"""Innocent, obviously — entry for make.fun u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1.

One 1024x1024 image: a golden retriever sitting proudly in exploded sofa
fluff, a piece stuck on its nose, pretending nothing happened. The program
copies the bundled entry.png to /output/entry.png.
"""

import os
import shutil


def write_entry() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    src = os.path.join(here, "entry.png")
    assert 0 < os.path.getsize(src) <= 1048576
    shutil.copyfile(src, dest)
    return dest


if __name__ == "__main__":
    print(write_entry())
