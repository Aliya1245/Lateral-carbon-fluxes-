"""Run Figure 2; plotting code is in src/aliya_sampling/plot_figure_2.py."""

from pathlib import Path
import sys


# Student settings: display and output only.
OUTPUT_DIR = "figures"
OUTPUT_FILENAME = "Figure_2.png"
SAVE_FIGURE = True
SHOW_FIGURE = True
OVERWRITE = True
DPI = 600
FIGURE_WIDTH_MM = 180
FONT_SCALE = 1.0
LINE_WIDTH_SCALE = 1.0
SHOW_BOGARD_REFERENCE = True
SHOW_MEAN_DIAMONDS = True
SHOW_BENCHMARK_LINE = True
SHOW_ZERO_LINE = True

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
            "2",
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
                "show_bogard_reference": SHOW_BOGARD_REFERENCE,
                "show_mean_diamonds": SHOW_MEAN_DIAMONDS,
                "show_benchmark_line": SHOW_BENCHMARK_LINE,
                "show_zero_line": SHOW_ZERO_LINE,
            },
        )
    except StudentWorkflowError as error:
        raise SystemExit(f"Figure 2 failed: {error}") from error
    if outputs:
        print(f"Figure 2 saved to {outputs[0]}")
    else:
        print("Figure 2 displayed without saving.")


if __name__ == "__main__":
    main()
