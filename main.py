import os

# Pemenang turnamen internal (88 karakter, gate 1-200):
# suara GPS kanonis ("You have arrived at your destination") yang
# dibelokkan ke danau, lalu ditutup "I quit" — GPS-nya sendiri yang
# menyerah duluan.
TEXT = "You have arrived at your destination. Unfortunately, your destination is a lake. I quit."

def main():
    # Penulisan entry.txt: direktori diambil dari MAKEFUN_OUTPUT_DIR
    # (default "/output"); gate karakter bounty 1-200 — TEXT 88 karakter,
    # jadi lolos tanpa pemotongan.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
