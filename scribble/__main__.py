from argparse import ArgumentParser
from pathlib import Path

from scribble import data, hero, tiles


def main():
    parser = ArgumentParser()
    parser.add_argument("--out", type=Path, default=Path("dist"))
    parser.add_argument("--login", default="YeahAkis")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    day = data.today()
    counts, total = data.contributions(args.login, day)
    images = hero.save(args.out / "hero.webp", day, counts, total)
    images[0].save(args.out / "hero.png")
    tiles.save(args.out)


if __name__ == "__main__":
    main()
