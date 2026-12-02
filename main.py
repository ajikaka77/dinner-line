import os

LINE = "We were never arguing about the thermostat — we were arguing about whose mother was right, and the thermostat just happened to be standing between us."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", os.path.dirname(os.path.abspath(__file__)))
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
