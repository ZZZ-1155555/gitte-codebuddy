---
name: pptx-generator
description: This skill should be used when creating, modifying, or generating PowerPoint (.pptx) presentations. Use for tasks like "Create a presentation about X," "Generate a PPT with these slides," "Make a PowerPoint about [topic]," or any request involving PowerPoint file creation or manipulation.
---

# PowerPoint Presentation Generator

## Overview

This skill enables the creation of PowerPoint presentations (.pptx files) programmatically. Use python-pptx library to generate slides with various layouts including title slides, content slides with bullet points, two-column layouts, and image slides.

## Quick Start

To create a PowerPoint presentation, use the bundled script at `scripts/pptx_generator.py`:

### Method 1: Direct Script Execution

```bash
# Create a basic presentation
python scripts/pptx_generator.py create "My Presentation" output.pptx

# Create from JSON structure
python scripts/pptx_generator.py json presentation_structure.json output.pptx
```

### Method 2: Python Module Import

```python
from scripts.pptx_generator import (
    create_basic_presentation,
    add_title_slide,
    add_content_slide,
    add_two_column_slide,
    create_presentation_from_structure
)

# Create a presentation
prs = Presentation()
add_title_slide(prs, "Welcome", "Introduction to Topic")
add_content_slide(prs, "Overview", ["Point 1", "Point 2", "Point 3"])
prs.save("presentation.pptx")
```

## Presentation Structure

Use the `create_presentation_from_structure()` function for complex presentations. The input JSON structure:

```json
{
  "title": "Presentation Title",
  "slides": [
    {
      "type": "title",
      "title": "Slide Title",
      "subtitle": "Subtitle (optional)"
    },
    {
      "type": "content",
      "title": "Slide Title",
      "content": ["Bullet point 1", "Bullet point 2", "Bullet point 3"]
    },
    {
      "type": "two_column",
      "title": "Slide Title",
      "left": ["Left item 1", "Left item 2"],
      "right": ["Right item 1", "Right item 2"]
    },
    {
      "type": "image",
      "title": "Slide Title",
      "image_path": "/path/to/image.png",
      "caption": "Optional caption"
    }
  ]
}
```

## Common Slide Types

### 1. Title Slide
Standard presentation title with optional subtitle.

### 2. Content Slide
Slide with title and bullet points for main content.

### 3. Two-Column Slide
Split layout for comparing two sets of information.

### 4. Image Slide
Slide with centered image and optional caption.

## Workflow

1. **Understand Requirements**: Identify the presentation topic, number of slides, and content structure.
2. **Plan Structure**: Determine slide types (title, content, two-column, image) and their sequence.
3. **Generate Structure**: Create the presentation data structure (JSON or Python).
4. **Execute Script**: Run the script to generate the .pptx file.
5. **Verify**: Check the generated presentation meets requirements.

## Available Functions

### Core Functions
- `create_basic_presentation(title, output_file)` - Create simple presentation
- `create_presentation_from_structure(data, output_file)` - Create from structured data

### Slide Builder Functions
- `add_title_slide(prs, title, subtitle)` - Add title slide
- `add_content_slide(prs, title, content_points)` - Add bullet point slide
- `add_two_column_slide(prs, title, left_content, right_content)` - Add two-column layout
- `add_image_slide(prs, title, image_path, caption)` - Add image slide

### Utility Functions
- `set_slide_background(prs, slide_index, color_tuple)` - Set slide background color

## Resources

### scripts/pptx_generator.py

Main script containing all PPT generation functions. Can be:
- Executed directly from command line
- Imported as a Python module
- Read and modified for customization

The script uses the `python-pptx` library, which must be installed:

```bash
pip install python-pptx
```

## Tips

- Keep text concise and use bullet points for readability
- Use appropriate slide types for different content
- Consider visual hierarchy with title and subtitle
- Test the generated presentation to ensure proper formatting
- For complex layouts, consider creating custom slide layouts in the script

## Error Handling

Common issues:
- **Module not found**: Install python-pptx with `pip install python-pptx`
- **Image not found**: Verify image paths are correct and accessible
- **File in use**: Close any open PowerPoint files before generating
- **Invalid JSON**: Check JSON structure matches expected format
