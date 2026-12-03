from pathlib import Path

SENTENCE = "You watered the cactus twice and me never — I am not thirsty, I am betrayed."

def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")
    print(SENTENCE)

if __name__ == "__main__":
    main()
