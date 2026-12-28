from pathlib import Path

ENTRY = "Mark, my daughter changed it after I grounded her. The hint says 'say sorry first' — she's just texted: 'two tries left, Mum.'"


def main():
    print(ENTRY)
    try:
        Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
