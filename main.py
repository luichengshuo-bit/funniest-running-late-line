"""Write the funniest running-late excuse entry text to output."""

import os

ENTRY_TEXT = (
    "I had to spend twenty minutes explaining to a trash panda that my "
    "left loafer was not a valid passport."
)

def main():
    output_dir = "/output"
    filename = "entry.txt"
    
    target_path = os.path.join(output_dir, filename)
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
