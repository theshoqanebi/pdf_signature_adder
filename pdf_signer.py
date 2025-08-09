import os
import fitz

def add_image_to_pdf(
    pdf_path,
    image_path,
    page_number=2,
    img_width=150,
    img_height=150,
    position="bottom_right",
    margins=None
):
    """
    Adds an image to a specific page of a PDF.

    Always saves as a new file with '_signed' appended to the filename.

    :param pdf_path: Path to PDF.
    :param image_path: Path to image file.
    :param page_number: Page number to sign (1-based).
    :param img_width: Image width (points).
    :param img_height: Image height (points).
    :param position: One of 'top_left', 'top_right', 'bottom_left', 'bottom_right'.
    :param margins: Dict with 'top', 'left', 'bottom', 'right' margins in points.
    :return: Path to saved PDF, or None if skipped.
    """
    if not os.path.isfile(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")
    if not os.path.isfile(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")

    doc = fitz.open(pdf_path)

    if page_number < 1 or page_number > doc.page_count:
        doc.close()
        return None

    page = doc[page_number - 1]
    page_width = page.rect.width
    page_height = page.rect.height

    if margins is None:
        margins = {"top": 10, "left": 10, "bottom": 10, "right": 10}

    if position == "top_left":
        x = margins["left"]
        y = margins["top"]
    elif position == "top_right":
        x = page_width - img_width - margins["right"]
        y = margins["top"]
    elif position == "bottom_left":
        x = margins["left"]
        y = page_height - img_height - margins["bottom"]
    elif position == "bottom_right":
        x = page_width - img_width - margins["right"]
        y = page_height - img_height - margins["bottom"]
    else:
        raise ValueError("Invalid position value")

    page.insert_image(
        fitz.Rect(x, y, x + img_width, y + img_height),
        filename=image_path
    )

    base, ext = os.path.splitext(pdf_path)
    save_path = f"{base}_signed{ext}"

    doc.save(save_path, incremental=False)
    doc.close()

    return save_path
