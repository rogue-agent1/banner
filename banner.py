#!/usr/bin/env python3
"""banner - Display text in decorative banners. Zero deps."""
import sys

STYLES = {
    "box": ("╔═╗║ ║╚═╝", lambda t,w: [f"╔{'═'*w}╗", f"║{t:^{w}}║", f"╚{'═'*w}╝"]),
    "star": ("***", lambda t,w: ['*'*(w+4), f"* {t:^{w}} *", '*'*(w+4)]),
    "dash": ("---", lambda t,w: ['-'*(w+4), f"| {t:^{w}} |", '-'*(w+4)]),
    "wave": ("~", lambda t,w: ['~'*(w+4), f"~ {t:^{w}} ~", '~'*(w+4)]),
}

def main():
    style = "box"
    if "--style" in sys.argv:
        idx = sys.argv.index("--style")
        style = sys.argv[idx+1]
        sys.argv.pop(idx); sys.argv.pop(idx)
    text = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "Hello, World!"
    w = len(text) + 2
    _, fn = STYLES.get(style, STYLES["box"])
    print("\n".join(fn(text, w)))

if __name__ == "__main__": main()
