import os

LINE = "sorry, I drafted the perfect reply in my head at 9am and my brain filed it under 'sent' with full confidence"


def main():
    out = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
