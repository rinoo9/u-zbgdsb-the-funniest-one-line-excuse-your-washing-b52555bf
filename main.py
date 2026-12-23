import os

ENTRY = (
    "I kept Dana's left sock because she stuffs 9kg into my 6kg drum "
    "every Sunday, and after 214 loads of her gym towels I "
    "took a hostage that had a matching pair."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
