"""
PPTX Generator - A utility script for creating PowerPoint presentations.

This script provides functions to generate PowerPoint presentations programmatically.
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
import sys


def create_basic_presentation(title="Presentation", output_file="output.pptx"):
    """
    Create a basic PowerPoint presentation with a title slide.

    Args:
        title (str): The title of the presentation
        output_file (str): The output filename

    Returns:
        str: Path to the created presentation file
    """
    prs = Presentation()
    slide_layout = prs.slide_layouts[0]  # Title slide
    slide = prs.slides.add_slide(slide_layout)

    # Set title
    title_shape = slide.shapes.title
    title_shape.text = title

    # Save presentation
    prs.save(output_file)
    return output_file


def add_title_slide(prs, title, subtitle=""):
    """
    Add a title slide to the presentation.

    Args:
        prs: Presentation object
        title (str): Slide title
        subtitle (str): Slide subtitle
    """
    slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(slide_layout)

    title_shape = slide.shapes.title
    title_shape.text = title

    subtitle_shape = slide.placeholders[1]
    subtitle_shape.text = subtitle


def add_content_slide(prs, title, content_points):
    """
    Add a content slide with bullet points.

    Args:
        prs: Presentation object
        title (str): Slide title
        content_points (list): List of bullet point strings
    """
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)

    title_shape = slide.shapes.title
    title_shape.text = title

    content_placeholder = slide.placeholders[1]
    text_frame = content_placeholder.text_frame
    text_frame.clear()

    for i, point in enumerate(content_points):
        if i == 0:
            p = text_frame.paragraphs[0]
        else:
            p = text_frame.add_paragraph()

        p.text = point
        p.level = 0


def add_two_column_slide(prs, title, left_content, right_content):
    """
    Add a slide with two columns of content.

    Args:
        prs: Presentation object
        title (str): Slide title
        left_content (list): Content for left column
        right_content (list): Content for right column
    """
    slide_layout = prs.slide_layouts[6]  # Blank layout
    slide = prs.slides.add_slide(slide_layout)

    # Add title
    left = Inches(0.5)
    top = Inches(0.3)
    width = Inches(9)
    height = Inches(0.8)

    title_box = slide.shapes.add_textbox(left, top, width, height)
    title_frame = title_box.text_frame
    title_frame.text = title
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.alignment = PP_ALIGN.CENTER

    # Left column
    left_col = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(4), Inches(5))
    left_frame = left_col.text_frame
    left_frame.word_wrap = True

    for i, item in enumerate(left_content):
        if i == 0:
            p = left_frame.paragraphs[0]
        else:
            p = left_frame.add_paragraph()
        p.text = item
        p.font.size = Pt(18)

    # Right column
    right_col = slide.shapes.add_textbox(Inches(5), Inches(1.5), Inches(4.5), Inches(5))
    right_frame = right_col.text_frame
    right_frame.word_wrap = True

    for i, item in enumerate(right_content):
        if i == 0:
            p = right_frame.paragraphs[0]
        else:
            p = right_frame.add_paragraph()
        p.text = item
        p.font.size = Pt(18)


def add_image_slide(prs, title, image_path, caption=""):
    """
    Add a slide with an image.

    Args:
        prs: Presentation object
        title (str): Slide title
        image_path (str): Path to image file
        caption (str): Optional image caption
    """
    slide_layout = prs.slide_layouts[6]  # Blank layout
    slide = prs.slides.add_slide(slide_layout)

    # Add title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = title
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.alignment = PP_ALIGN.CENTER

    # Add image
    slide.shapes.add_picture(image_path, Inches(0.5), Inches(1.5), width=Inches(9))

    # Add caption if provided
    if caption:
        caption_box = slide.shapes.add_textbox(Inches(0.5), Inches(6.5), Inches(9), Inches(0.5))
        caption_frame = caption_box.text_frame
        caption_frame.text = caption
        caption_para = caption_frame.paragraphs[0]
        caption_para.font.size = Pt(14)
        caption_para.font.italic = True
        caption_para.alignment = PP_ALIGN.CENTER


def set_slide_background(prs, slide_index, color_tuple):
    """
    Set the background color of a specific slide.

    Args:
        prs: Presentation object
        slide_index (int): Index of the slide (0-based)
        color_tuple (tuple): RGB color tuple (r, g, b)
    """
    if slide_index >= len(prs.slides):
        return

    slide = prs.slides[slide_index]
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(*color_tuple)


def create_presentation_from_structure(presentation_data, output_file="output.pptx"):
    """
    Create a complete presentation from a structured data format.

    Args:
        presentation_data (dict): Dictionary containing presentation structure
            {
                "title": "Presentation Title",
                "slides": [
                    {
                        "type": "title",
                        "title": "Slide Title",
                        "subtitle": "Subtitle"
                    },
                    {
                        "type": "content",
                        "title": "Slide Title",
                        "content": ["Point 1", "Point 2", "Point 3"]
                    },
                    {
                        "type": "two_column",
                        "title": "Slide Title",
                        "left": ["Item 1", "Item 2"],
                        "right": ["Item 3", "Item 4"]
                    }
                ]
            }
        output_file (str): Output filename

    Returns:
        str: Path to created presentation
    """
    prs = Presentation()

    for slide_data in presentation_data.get("slides", []):
        slide_type = slide_data.get("type")

        if slide_type == "title":
            add_title_slide(
                prs,
                slide_data.get("title", ""),
                slide_data.get("subtitle", "")
            )
        elif slide_type == "content":
            add_content_slide(
                prs,
                slide_data.get("title", ""),
                slide_data.get("content", [])
            )
        elif slide_type == "two_column":
            add_two_column_slide(
                prs,
                slide_data.get("title", ""),
                slide_data.get("left", []),
                slide_data.get("right", [])
            )
        elif slide_type == "image":
            add_image_slide(
                prs,
                slide_data.get("title", ""),
                slide_data.get("image_path", ""),
                slide_data.get("caption", "")
            )

    prs.save(output_file)
    return output_file


def main():
    """Main function for command-line usage."""
    if len(sys.argv) < 2:
        print("Usage: python pptx_generator.py <command> [args]")
        print("Commands:")
        print("  create <title> [output] - Create basic presentation")
        print("  json <json_file> [output] - Create presentation from JSON structure")
        sys.exit(1)

    command = sys.argv[1]

    if command == "create":
        title = sys.argv[2] if len(sys.argv) > 2 else "Presentation"
        output = sys.argv[3] if len(sys.argv) > 3 else "output.pptx"
        result = create_basic_presentation(title, output)
        print(f"Created presentation: {result}")

    elif command == "json":
        import json
        json_file = sys.argv[2] if len(sys.argv) > 2 else "presentation.json"
        output = sys.argv[3] if len(sys.argv) > 3 else "output.pptx"

        with open(json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

        result = create_presentation_from_structure(data, output)
        print(f"Created presentation: {result}")

    else:
        print(f"Unknown command: {command}")
        sys.exit(1)


if __name__ == "__main__":
    main()
