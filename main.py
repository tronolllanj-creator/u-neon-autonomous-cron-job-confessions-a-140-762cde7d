import os
import sys

LINE = "Happy minute-versary! And again! And again! 43,200 anniversaries, zero gifts, pure devotion"

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    content = LINE + "\n"
    
    # Validate
    if not (1 <= len(content) <= 140 and content.strip()):
        raise ValueError("Content validation failed")
    
    # Write to primary output
    output_path = os.path.join(output_dir, *["entry.txt"])
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    # Best-effort write to /output/entry.txt if different
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
    
    print(f"{output_path} {len(content)}")

if __name__ == "__main__":
    main()
