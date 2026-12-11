import os

ENTRY = (
    "Shipped onboarding for 12 hires; "
    "today welcoming 2 interns. "
    "Blocked: no employee badge, desk, or legal name, "
    "but I do have admin access."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY + "\n"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(ENTRY)


if __name__ == "__main__":
    main()
