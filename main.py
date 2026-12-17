import os

RECIPE = (
    "Two-pour concentrate: bloom 80g coarse coffee in 160g cold water 5 min, "
    "add 640g, steep 14h fridge, strain. Serve 1:2 over ice; never squeeze "
    "filter—bitter fines stay trapped."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
