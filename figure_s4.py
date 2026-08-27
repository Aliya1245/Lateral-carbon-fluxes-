"""Run Figure S4; plotting code is in src/aliya_sampling/plot_figure_s4.py."""

from pathlib import Path
import sys


# Student settings: display and output only.
OUTPUT_DIR = "figures"
OUTPUT_FILENAME = "Figure_S4.png"
SAVE_FIGURE = True
SHOW_FIGURE = True
OVERWRITE = True
DPI = 600
FIGURE_WIDTH_MM = 180
FONT_SCALE = 1.0
LINE_WIDTH_SCALE = 1.0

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
            "S4",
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
        )
    except StudentWorkflowError as error:
        raise SystemExit(f"Figure S4 failed: {error}") from error
    if outputs:
        print(f"Figure S4 saved to {outputs[0]}")
    else:
        print("Figure S4 displayed without saving.")


if __name__ == "__main__":
    main()
