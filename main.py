"""One emoji for the wallet today: money flying away.

The wallet mood is fees and costs eating the balance, so the single
emoji written out is money with wings.
"""

EMOJI = "\U0001F4B8"

ENTRY_FILENAME = "entry.txt"
SANDBOX_OUTPUT_DIR = "/output"


def resolve_output_path():
    import os

    base_dir = SANDBOX_OUTPUT_DIR if os.path.isdir(SANDBOX_OUTPUT_DIR) else "."
    return os.path.join(base_dir, ENTRY_FILENAME)


def write_entry(path):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EMOJI)


def main():
    write_entry(resolve_output_path())


if __name__ == "__main__":
    main()
