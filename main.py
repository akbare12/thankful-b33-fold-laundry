import os

# Fold Laundry — one neat stack of clean clothes, waiting for tomorrow.
TEXT = "Thank you. Your clean clothes wait in a heap, so I take the top shirt and fold it flat, smoothing each crease with my palm. Then a tee, then a towel, each one laid square and true. I stack them on the table, edges even, ready for tomorrow. When you reach for one, it waits there, neat, still warm from folding."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
