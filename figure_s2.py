"""Run Figure S2; plotting code is in src/aliya_sampling/plot_figure_s2.py."""

from pathlib import Path
import sys


# Student settings: display and output only.
OUTPUT_DIR = "figures"
OUTPUT_FILENAME = "Figure_S2.png"
SAVE_FIGURE = True
SHOW_FIGURE = True
OVERWRITE = True
DPI = 600
FIGURE_WIDTH_MM = 200
FONT_SCALE = 1.0
LINE_WIDTH_SCALE = 1.0
SHOW_REFERENCE_GUIDES = True
SHOW_TWO_M2_GUIDE = False
SHOW_MINIMUM_ANNOTATIONS = True
SHOW_ZERO_LINES = True

# Advanced: leave False to redraw without restricted raw data.
REBUILD_SCIENTIFIC_PRODUCTS = False


PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from aliya_sampling.figure_workflow import (  # noqa: E402
    StudentWorkflowError,
    render_student_figure,
)


def main():
    try:
        outputs = render_student_figure(
            "S2",
            output_dir=OUTPUT_DIR,
            output_filename=OUTPUT_FILENAME,
            save_figure=SAVE_FIGURE,
            show_figure=SHOW_FIGURE,
            overwrite=OVERWRITE,
            dpi=DPI,
            figure_width_mm=FIGURE_WIDTH_MM,
            font_scale=FONT_SCALE,
            line_width_scale=LINE_WIDTH_SCALE,
            rebuild_scientific_products_first=(
                REBUILD_SCIENTIFIC_PRODUCTS
            ),
            plot_options={
                "show_reference_guides": SHOW_REFERENCE_GUIDES,
                "show_two_m2_guide": SHOW_TWO_M2_GUIDE,
                "show_minimum_annotations": (
                    SHOW_MINIMUM_ANNOTATIONS
                ),
                "show_zero_lines": SHOW_ZERO_LINES,
            },
        )
    except StudentWorkflowError as error:
        raise SystemExit(f"Figure S2 failed: {error}") from error
    if outputs:
        print(f"Figure S2 saved to {outputs[0]}")
    else:
        print("Figure S2 displayed without saving.")


if __name__ == "__main__":
    main()
