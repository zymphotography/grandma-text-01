"""Grandma's funniest one-liner text (at most 120 characters)."""

LINE = (
    "Hi sweetie, I sent you a photo of my thumb. "
    "The casserole is behind it. Call when you can. Love, Grandma."
)


def main() -> None:
    assert len(LINE) <= 120
    print(LINE)


if __name__ == "__main__":
    main()
