from pathlib import Path


def main() -> None:
    excuse = (
        "With my context window, every sixty seconds genuinely feels like "
        "a brand-new month."
    )
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(excuse + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
