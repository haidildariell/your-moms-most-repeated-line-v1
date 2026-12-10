import os


LINE = "Ibu sudah bilang seratus kali, handuk basah jangan dilempar ke kasur, gantung di jemuran belakang."


def write_entry():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return path


def main():
    return write_entry()


if __name__ == "__main__":
    main()
