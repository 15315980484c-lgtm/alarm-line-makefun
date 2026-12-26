"""Write the one-line alarm-clock entry to /output/entry.txt."""

import os

ENTRY = (
    "Listen, alarm, I negotiated with my left sock, the ceiling fan, "
    "and Tuesday itself: we voted 3-to-1 that you are now a decorative gong."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError as exc:
        print(f"Could not write /output/entry.txt: {exc}")


if __name__ == "__main__":
    main()
