#!/usr/bin/env python3
"""표지(620px)와 맛보기 스트립(780px 폭, 최대 8쪽)을 JPG로 만드는 도구.

사용법:
  # 페이지 이미지들을 스트립으로 합치기 (최대 8장)
  python3 build_strips.py strip assets/strip-7.jpg page1.jpg page2.jpg ...

  # PDF에서 앞 8쪽만 스트립으로 만들기 (PyMuPDF 필요, 선택)
  python3 build_strips.py pdf assets/strip-7.jpg book.pdf

  # 표지 이미지를 폭 620px JPG로 줄이기
  python3 build_strips.py cover assets/cover-7.jpg cover-source.png

필요한 것: Pillow (pip install Pillow)
PDF 변환은 선택 사항이며 PyMuPDF가 있을 때만 동작합니다 (pip install PyMuPDF).

공개 범위 주의:
- 유료 책은 전권을 넣지 말고, 표지와 목차를 포함해 최대 8쪽만 공개하세요.
- 공개 허가된 원문이 없다면 새 예시를 작성하고 「판매본 발췌 아님」이라고 표시하세요.
- 저자 실명과 특정 지역명은 화면·코드·이미지에 넣지 마세요.
  표기는 「제니샘」과 「제니AI 스튜디오」로 통일합니다.
"""
import sys

try:
    from PIL import Image
except ImportError:
    sys.exit("Pillow가 필요합니다: pip install Pillow")

COVER_W = 620
STRIP_W = 780
MAX_PAGES = 8


def resize_to_width(img, width):
    if img.width == width:
        return img.convert("RGB")
    height = round(img.height * width / img.width)
    return img.convert("RGB").resize((width, height), Image.LANCZOS)


def save_cover(out_path, src_path):
    with Image.open(src_path) as img:
        cover = resize_to_width(img, COVER_W)
    cover.save(out_path, "JPEG", quality=88)
    print(f"표지 저장: {out_path} ({cover.width}x{cover.height})")


def save_strip(out_path, page_images):
    """같은 높이로 맞춘 페이지들을 세로로 이어 붙인다 (최대 8쪽)."""
    pages = [resize_to_width(img, STRIP_W) for img in page_images[:MAX_PAGES]]
    if not pages:
        sys.exit("페이지가 없습니다.")
    page_h = max(p.height for p in pages)
    # 모든 쪽을 같은 높이로 맞춘다 (짧은 쪽은 아이보리 배경으로 채움)
    strip = Image.new("RGB", (STRIP_W, page_h * len(pages)), (252, 248, 238))
    for i, page in enumerate(pages):
        strip.paste(page, (0, i * page_h))
    strip.save(out_path, "JPEG", quality=84)
    print(f"스트립 저장: {out_path} ({strip.width}x{strip.height}, {len(pages)}쪽, 쪽 높이 {page_h}px)")


def strip_from_images(out_path, src_paths):
    images = []
    for path in src_paths[:MAX_PAGES]:
        with Image.open(path) as img:
            images.append(img.copy())
    save_strip(out_path, images)


def strip_from_pdf(out_path, pdf_path):
    try:
        import fitz  # PyMuPDF (선택)
    except ImportError:
        sys.exit("PDF 변환에는 PyMuPDF가 필요합니다: pip install PyMuPDF")
    doc = fitz.open(pdf_path)
    images = []
    for page in list(doc)[:MAX_PAGES]:  # 최대 8쪽만
        pix = page.get_pixmap(dpi=150)
        img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        images.append(img)
    save_strip(out_path, images)


def main(argv):
    if len(argv) < 4:
        print(__doc__)
        return 1
    mode, out_path, sources = argv[1], argv[2], argv[3:]
    if mode == "cover":
        save_cover(out_path, sources[0])
    elif mode == "strip":
        strip_from_images(out_path, sources)
    elif mode == "pdf":
        strip_from_pdf(out_path, sources[0])
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
