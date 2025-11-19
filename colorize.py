"""
colorize_simple.py
3 metode colorization TANPA model / TANPA download.
"""

import cv2
import numpy as np
import argparse


# ---------------------------------------------------------
# 1) COLORMAP (paling simpel)
# ---------------------------------------------------------
def colorize_colormap(input_path):
    gray = cv2.imread(input_path, cv2.IMREAD_GRAYSCALE)
    if gray is None:
        raise FileNotFoundError(input_path)

    color = cv2.applyColorMap(gray, cv2.COLORMAP_PARULA)
    return color


# ---------------------------------------------------------
# 2) WARM (natural sepia modern)
# ---------------------------------------------------------
def colorize_warm(input_path):
    gray = cv2.imread(input_path, cv2.IMREAD_GRAYSCALE)
    if gray is None:
        raise FileNotFoundError(input_path)

    b = gray * 0.6
    g = gray
    r = gray * 0.9 + 25

    return cv2.merge([
        np.clip(b, 0, 255).astype("uint8"),
        np.clip(g, 0, 255).astype("uint8"),
        np.clip(r, 0, 255).astype("uint8")
    ])


# ---------------------------------------------------------
# 3) LAB SHIFTING (paling realistis TANPA DL)
# ---------------------------------------------------------
def colorize_lab(input_path):
    gray = cv2.imread(input_path, cv2.IMREAD_GRAYSCALE)
    if gray is None:
        raise FileNotFoundError(input_path)

    # Ubah grayscale jadi BGR dulu
    gray_bgr = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

    # Baru convert ke LAB
    lab = cv2.cvtColor(gray_bgr, cv2.COLOR_BGR2LAB)
    L, A, B = cv2.split(lab)

    # Tambahkan warna halus
    A = A + 10
    B = B + 20

    # Blur supaya tidak blok-blok
    A = cv2.GaussianBlur(A, (31, 31), 0)
    B = cv2.GaussianBlur(B, (31, 31), 0)

    lab_out = cv2.merge([L, A, B])
    out = cv2.cvtColor(lab_out, cv2.COLOR_LAB2BGR)

    return out


# ---------------------------------------------------------
# MAIN CLI
# ---------------------------------------------------------
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", default="out.jpg")
    parser.add_argument("--method", choices=["colormap", "warm", "lab"], default="lab")
    args = parser.parse_args()

    if args.method == "colormap":
        out = colorize_colormap(args.input)
    elif args.method == "warm":
        out = colorize_warm(args.input)
    else:
        out = colorize_lab(args.input)

    cv2.imwrite(args.output, out)
    print("Saved ->", args.output)


if __name__ == "__main__":
    main()
